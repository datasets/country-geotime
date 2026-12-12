# Fact check: country-geotime

```sh
sort -t, -k9 -n -r data/countries.csv | head -6
sort -t, -k7 -n -r data/countries.csv | head -4
grep -E "^(RU|CN|NP|IN|FR)," data/country-time-zones.csv | cut -d, -f1,3,4
```
Cross-check: GeoNames countryInfo.txt neighbours column; IANA zone.tab.
