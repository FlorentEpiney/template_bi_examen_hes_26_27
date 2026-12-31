import os
from pathlib import Path

# --- Paths -------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
# Override with the ACCOR_DATA_FILE environment variable to use another file.
DATA_FILE = Path(os.environ.get("ACCOR_DATA_FILE", BASE_DIR / "Data_Accor.xlsx"))
CACHE_DIR = BASE_DIR / ".cache"          # parsed data is cached here (Excel is slow to read)

# --- Source column names -> internal names ----------------------------------
COLUMN_RENAMES = {
    "Date": "date",
    "IdReservation": "reservation_id",
    "booking channel": "channel",
    "City": "city",
    "Country": "country",
    "Continent": "continent",
    "Amount": "amount",
    "MemberDiscount": "member_discount",
    "RoomServices": "room_services",
    "NbRooms": "nb_rooms",
    "Hotel": "brand",
    "TypeOfRoom": "room_type",
    "ReasonForStay": "reason",
}

# Fixes for inconsistent spellings found in the source file.
VALUE_FIXES = {
    "channel": {"On-Line": "On-line"},
    "continent": {"ND": "Unknown"},
}

# --- Dimensions offered as filters / breakdowns (internal name -> label) -----
FILTER_DIMENSIONS = {
    "continent": "Continent",
    "country": "Country",
    "channel": "Booking channel",
    "reason": "Reason for stay",
    "room_type": "Room type",
}
BREAKDOWN_DIMENSIONS = {
    "channel": "Booking channel",
    "reason": "Reason for stay",
    "room_type": "Room type",
    "continent": "Continent",
}

# --- Metrics -----------------------------------------------------------------
METRICS = {
    "revenue": "Revenue",
    "reservations": "Reservations",
}

# --- Colours (validated reference palette, light mode) -----------------------
# Categorical slots are assigned to entities in a fixed order so that a brand
# keeps its colour whatever the filters are. The first three slots pass the
# colour-blind safety checks for every pair.
CATEGORICAL = ["#257de0", "#f47230", "#00b894"]
BRAND_ORDER = ["Ibis", "Sofitel", "Mercure"]
BRAND_COLORS = dict(zip(BRAND_ORDER, CATEGORICAL))

# Single-hue sequential ramp (light -> dark) for magnitude (map, heatmap).
SEQUENTIAL = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd", "#1757ac", "#0e3d7e"]
SINGLE_SERIES = "#257de0"

INK = {
    "primary": "#191919",
    "secondary": "#666666",
    "grid": "#e7e7e7",
    "axis": "#c2c2c2",
    "surface": "#ffffff",
}
FONT_FAMILY = 'system-ui, -apple-system, "Segoe UI", sans-serif'

# --- Trend time step ---------------------------------------------------------
# (max span in days, pandas period code, unit label, hover date format).
# The first grain whose max span covers the selected period is used.
TIME_GRAINS = [
    (62, "D", "day", "%a %d %b %Y"),
    (366, "W", "week", "Week of %d %b %Y"),
    (None, "M", "month", "%B %Y"),
]
SHOW_MARKERS_UP_TO = 31      # draw point markers when a line has this many points or fewer

# --- Misc --------------------------------------------------------------------
TOP_N_CITIES = 10
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
"""Country name (as written in the source file) -> ISO-3166 alpha-3 code, used by the map.

Add a line here if a new country appears in the data; unmapped countries are
simply left off the map (they still count in every other chart).
"""

ISO3 = {
    "ALBANIA": "ALB", "ALGERIA": "DZA", "AUSTRIA": "AUT", "AZERBAIJAN": "AZE",
    "BANGLADESH": "BGD", "BELGIUM": "BEL", "BOSNIA AND HERZEGOVINA": "BIH",
    "BRAZIL": "BRA", "BULGARIA": "BGR", "CANADA": "CAN", "CHINA": "CHN",
    "CONGO, THE DEMOCRATIC REPUBLIC OF THE": "COD", "CROATIA": "HRV",
    "CYPRUS": "CYP", "CZECH REPUBLIC": "CZE", "DENMARK": "DNK", "EGYPT": "EGY",
    "ETHIOPIA": "ETH", "FINLAND": "FIN", "FRANCE": "FRA", "GAMBIA": "GMB",
    "GEORGIA": "GEO", "GERMANY": "DEU", "GREECE": "GRC", "GUINEA-BISSAU": "GNB",
    "HUNGARY": "HUN", "ICELAND": "ISL", "INDIA": "IND", "IRELAND": "IRL",
    "ISRAEL": "ISR", "ITALY": "ITA", "JORDAN": "JOR", "KENYA": "KEN",
    "KOSOVO": "XKX", "KUWAIT": "KWT", "LATVIA": "LVA", "LEBANON": "LBN",
    "LIBYAN ARAB JAMAHIRIYA": "LBY", "LITHUANIA": "LTU", "LUXEMBOURG": "LUX",
    "MACEDONIA, THE FORMER YUGOSLAV REPUBLIC OF": "MKD", "MALTA": "MLT",
    "MAURITIUS": "MUS", "MOLDOVA, REPUBLIC OF": "MDA", "MONTENEGRO": "MNE",
    "MOROCCO": "MAR", "NETHERLANDS": "NLD", "NIGER": "NER", "NIGERIA": "NGA",
    "NORWAY": "NOR", "POLAND": "POL", "PORTUGAL": "PRT", "QATAR": "QAT",
    "ROMANIA": "ROU", "RUSSIAN FEDERATION": "RUS", "SAUDI ARABIA": "SAU",
    "SENEGAL": "SEN", "SERBIA": "SRB", "SLOVAKIA": "SVK", "SLOVENIA": "SVN",
    "SPAIN": "ESP", "SWEDEN": "SWE", "SWITZERLAND": "CHE",
    "SYRIAN ARAB REPUBLIC": "SYR", "TUNISIA": "TUN", "TURKEY": "TUR",
    "UGANDA": "UGA", "UKRAINE": "UKR", "UNITED ARAB EMIRATES": "ARE",
    "UNITED KINGDOM": "GBR", "UNITED STATES": "USA", "VENEZUELA": "VEN",
}

# Friendlier display names for the long official names in the source.
DISPLAY_NAMES = {
    "CONGO, THE DEMOCRATIC REPUBLIC OF THE": "DR Congo",
    "LIBYAN ARAB JAMAHIRIYA": "Libya",
    "MACEDONIA, THE FORMER YUGOSLAV REPUBLIC OF": "North Macedonia",
    "MOLDOVA, REPUBLIC OF": "Moldova",
    "RUSSIAN FEDERATION": "Russia",
    "SYRIAN ARAB REPUBLIC": "Syria",
}


def display_name(raw: str) -> str:
    """'UNITED KINGDOM' -> 'United Kingdom', with overrides for long names."""
    return DISPLAY_NAMES.get(raw, raw.title())
