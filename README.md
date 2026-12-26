Which countries span the most time zones, and which have the most neighbours? This dataset lists the time zones each of 250 countries and territories uses, with standard and summer offsets from UTC, and the countries GeoNames lists as sharing a land border. It joins GeoNames' country and time-zone files with the IANA time zone database, the one computers use to tell the time, and complements [country codes](https://datahub.io/core/country-codes).

## What stands out

- **Russia spans 11 time zones**, from UTC+02:00 in Kaliningrad to UTC+12:00 in Kamchatka. The United States (6, without its territories), Canada and Australia (5 each) come next.
- **Russia and China each border 14 countries**, the most; Brazil borders 10. 87 countries and territories have no land neighbours listed.
- **Not every time zone is a whole hour.** 37 different standard offsets are in use, 11 of them not on the hour, such as India's UTC+05:30, Nepal's UTC+05:45 and New Zealand's Chatham Islands at UTC+12:45.

## Data

- `data/country-time-zones.csv`: one row per country and IANA time zone (418), with GeoNames' raw (standard) offset, the offsets in force on 1 January and 1 July 2026, whether they differ (daylight saving time; Morocco changes clocks for Ramadan instead, which this does not catch), and IANA's note on the region a zone covers.
- `data/country-neighbours.csv`: one row per country and land neighbour (646 rows, each border in both directions).
- `data/countries.csv`: each country with its ISO codes, continent, capital, number of land neighbours, number of time zones and its westernmost and easternmost offsets.

## Caveats

- **Territories count separately.** Metropolitan France has one time zone; the often-quoted 12 include overseas territories that have their own codes here (French Polynesia, Réunion and others) and Clipperton, which is not listed.
- **Time zones are the IANA ones**, which follow local practice: China officially uses one time zone, but the IANA list adds Xinjiang Time (UTC+06:00) for Urumqi. Antarctica counts the zones used at research stations.
- **Kosovo** (XK, a code GeoNames uses; Kosovo has no ISO code) has no time zone listed in GeoNames; it uses Central European Time.
- **Borders are land borders as GeoNames lists them**, and the list is not complete (Canada and Greenland share Hans Island but are not listed); sea neighbours are not included. Offsets are those in force in 2026 and change when governments change their clocks.

## Source and licence

[GeoNames](https://www.geonames.org/) `countryInfo.txt` and `timeZones.txt` (offsets for 1 January and 1 July 2026), and the [IANA Time Zone Database](https://www.iana.org/time-zones) release 2026f (`zone.tab`, `iso3166.tab`), retrieved 12 December 2026 and archived in `archive/`.

Licence: [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). GeoNames: "This work is licensed under a Creative Commons Attribution 4.0 License". The IANA tz database files are in the public domain. Credit: GeoNames (geonames.org); IANA Time Zone Database.

Changes made here: files joined and reshaped; offsets written as UTC+hh:mm; obsolete codes (CS, Serbia and Montenegro; AN, Netherlands Antilles) left out; Namibia's standard offset corrected from GeoNames' UTC+01:00 to UTC+02:00, which it has used all year since 2017; counts computed.

## Upkeep

Frozen snapshot, retrieved 12 December 2026. Time zone rules change a few times a year; `scripts/build.py` rebuilds every table from the archived files.
