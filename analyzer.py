import argparse
import csv
from datetime import date, datetime, timedelta
from decimal import Decimal, InvalidOperation
from pathlib import Path

SHEET_ID = "1TXFnU2gNdotm-utKqCdkYmyad5BvKMsmtDjzdDk8hRw"
SCOPE = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
HEADERS = ("Data odczytu", "Trasa", "Data wylotu", "Cena łącznie", "Waluta")


def read_sheet(credentials_path, token_path):
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials
    from google_auth_oauthlib.flow import InstalledAppFlow
    from googleapiclient.discovery import build

    credentials = None
    if token_path.exists():
        credentials = Credentials.from_authorized_user_file(str(token_path), SCOPE)
    if not credentials or not credentials.valid:
        if credentials and credentials.expired and credentials.refresh_token:
            credentials.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_path), SCOPE)
            credentials = flow.run_local_server(port=0)
        token_path.write_text(credentials.to_json(), encoding="utf-8")
    with build("sheets", "v4", credentials=credentials) as client:
        response = client.spreadsheets().values().get(
            spreadsheetId=SHEET_ID,
            range="'Odczyty'!A:E",
            valueRenderOption="FORMATTED_VALUE",
        ).execute()
    return response.get("values", [])


def parse_date(value):
    value = value.strip()
    try:
        return date.fromisoformat(value)
    except ValueError:
        return datetime.strptime(value, "%d.%m.%Y").date()


def daily_prices(rows):
    if not rows:
        raise ValueError("Zakładka Odczyty jest pusta.")
    header, *records = rows
    positions = {key: header.index(key) for key in HEADERS if key in header}
    missing = set(HEADERS) - positions.keys()
    if missing:
        raise ValueError("Brak kolumn: " + ", ".join(sorted(missing)))

    offers = {}
    days = set()
    legs = set()
    warnings = []
    for line, row in enumerate(records, 2):
        fields = {key: str(row[i]).strip() if i < len(row) else "" for key, i in positions.items()}
        route = fields["Trasa"].upper()
        try:
            if not route:
                raise ValueError("brak trasy")
            departure = parse_date(fields["Data wylotu"])
            observed = parse_date(fields["Data odczytu"])
            leg = (route, departure)
            legs.add(leg)
            days.add(observed)
            raw = "".join(fields["Cena łącznie"].split()).removesuffix("zł").replace(",", ".")
            price = Decimal(raw)
            if fields["Waluta"].upper() != "PLN" or not price.is_finite() or price <= 0:
                raise ValueError("oczekiwano dodatniej ceny w PLN")
        except (ValueError, InvalidOperation):
            warnings.append(f"Wiersz {line} ({route}): brak poprawnej daty lub dodatniej ceny PLN.")
            continue
        key = (observed, leg)
        if key in offers:
            warnings.append(f"Wiersz {line}: kolejna oferta {route} (wylot {departure}) z {observed}. Wybrano minimum.")
        offers[key] = min(price, offers.get(key, price))

    if not days:
        raise ValueError("Brak odczytów dla wybranych tras i dat wylotu.")
    first, last = min(days), max(days)
    legs = sorted(legs, key=lambda leg: (leg[1], leg[0]))
    labels = [f"{route} · {departure}" for route, departure in legs]
    labels.append("Suma wszystkich lotów")
    result = []
    for offset in range((last - first).days + 1):
        day = first + timedelta(days=offset)
        prices = [offers.get((day, leg)) for leg in legs]
        total = sum(prices, Decimal(0)) if all(p is not None for p in prices) else None
        result.append((day, *prices, total))
    return result, warnings, labels


def summarize(rows, warnings, labels):
    lines = ["# Historia cen lotów", "", f"Zakres obserwacji: {rows[0][0]} – {rows[-1][0]}", ""]
    lines += ["Każda seria oznacza parę: trasa i data wylotu. Suma obejmuje wszystkie serie, "
              "w tym alternatywne połączenia; nie oznacza ceny jednego planu podróży. "
              "Jest dostępna tylko dla dni z ceną każdej serii.", ""]
    lines += ["| Seria | Ostatni dostępny odczyt | Minimum i daty | Maksimum | Zmiana od pierwszego odczytu |",
              "| --- | --- | --- | --- | --- |"]
    for column, label in enumerate(labels, 1):
        observed = [(row[0], row[column]) for row in rows if row[column] is not None]
        if not observed:
            lines.append(f"| {label} | brak | brak | brak | brak |")
            continue
        latest_day, latest = observed[-1]
        low, high = min(p for _, p in observed), max(p for _, p in observed)
        low_days = ", ".join(str(d) for d, p in observed if p == low)
        change = latest - observed[0][1]
        lines.append(f"| {label} | {latest:.2f} PLN ({latest_day}) | {low:.2f} PLN ({low_days}) | "
                     f"{high:.2f} PLN | {change:+.2f} PLN |")
    lines += ["", "## Brakujące obserwacje", ""]
    for column, label in enumerate(labels, 1):
        gaps = ", ".join(str(row[0]) for row in rows if row[column] is None)
        lines.append(f"- {label}: {gaps or 'brak luk w analizowanym zakresie'}.")
    if warnings:
        lines += ["", "## Uwagi do danych", "", *(f"- {message}" for message in warnings)]
    return "\n".join(lines) + "\n"


def write_report(rows, warnings, labels, output):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    output.mkdir(parents=True, exist_ok=True)
    (output / "podsumowanie.md").write_text(summarize(rows, warnings, labels), encoding="utf-8")
    with (output / "ceny-dzienne.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(("Data odczytu", *labels))
        writer.writerows(rows)

    dates = [row[0] for row in rows]
    import matplotlib.dates as mdates
    filenames = ["wszystkie-loty.png"]
    fig, ax = plt.subplots(figsize=(14, 8), layout="constrained")
    markers = ("o", "s", "^", "D", "v", "P", "X", "<", ">", "*")
    styles = ("-", "--", "-.", ":")
    colors = plt.get_cmap("tab20")
    for column, title in enumerate(labels[:-1], 1):
        prices = [float(row[column]) if row[column] is not None else float("nan") for row in rows]
        index = column - 1
        ax.plot(dates, prices, label=title, marker=markers[index % len(markers)],
                linestyle=styles[index % len(styles)], color=colors(index % 20),
                markerfacecolor="none", markersize=7, linewidth=2)
    ax.set(title=f"Historia cen wszystkich lotów · {dates[0]} – {dates[-1]}",
           xlabel="Data odczytu", ylabel="Cena łącznie [PLN]")
    ax.set_ylim(bottom=0)
    ax.grid(axis="y", alpha=0.25)
    locator = mdates.AutoDateLocator(minticks=3, maxticks=12)
    ax.xaxis.set_major_locator(locator)
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m.%Y"))
    ax.tick_params(axis="x", labelrotation=30)
    ax.legend(title="Trasa · data wylotu", loc="upper center", bbox_to_anchor=(0.5, -0.18),
              ncol=min(3, len(labels) - 1), frameon=False)
    # Identical series overlap by design; explicitly name them in the chart.
    identical = {}
    for column, label in enumerate(labels[:-1], 1):
        identical.setdefault(tuple(row[column] for row in rows), []).append(label)
    overlaps = [" = ".join(names) for names in identical.values() if len(names) > 1]
    if overlaps:
        from textwrap import fill
        ax.text(0, 1.02, fill("Identyczne ceny (linie nakładają się): " + "; ".join(overlaps), 110),
                transform=ax.transAxes, fontsize=9, va="bottom")
        ax.set_title(ax.get_title(), pad=48)
    fig.savefig(output / filenames[0], dpi=150)
    plt.close(fig)
    # Remove only charts listed as generated by this program, including legacy names.
    manifest = output / "wykresy.json"
    import json
    previous = json.loads(manifest.read_text(encoding="utf-8")) if manifest.exists() else ["wylot.png", "powrot.png", "razem.png"]
    for name in previous:
        if name not in filenames and Path(name).name == name and name.endswith(".png"):
            (output / name).unlink(missing_ok=True)
    manifest.write_text(json.dumps(filenames, ensure_ascii=False, indent=2), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="Analizuje wszystkie pary trasa–data wylotu z arkusza.")
    parser.add_argument("--csv", type=Path, help="Odczytaj lokalny eksport CSV zamiast Google Sheets.")
    parser.add_argument("--credentials", type=Path, default=Path("credentials.json"))
    parser.add_argument("--token", type=Path, default=Path("token.json"))
    parser.add_argument("--output", type=Path, default=Path("raport"))
    args = parser.parse_args()
    try:
        if args.csv:
            with args.csv.open(encoding="utf-8-sig", newline="") as stream:
                rows = list(csv.reader(stream))
        else:
            rows = read_sheet(args.credentials, args.token)
        write_report(*daily_prices(rows), args.output)
    except (OSError, ValueError, ImportError) as error:
        parser.exit(1, f"Błąd: {error}\n")
    print(f"Raport zapisano w {args.output.resolve()}")


if __name__ == "__main__":
    main()
