# Bresee Siding Cut Calculator

A web calculator for siding installers to determine cut lists from wall measurements.

## Live Demo

`https://eskal8.github.io/bresee-siding/`

## Usage

1. Enter wall height (8", 9", or 10")
2. Enter wall width in feet
3. Add windows/doors (width × height in inches)
4. Click "Calculate Cuts"

## Output

- Panels needed
- Waste analysis
- Visual cut pieces

## To Deploy

```bash
cd "C:/Users/krimi/Downloads/Data work/bresee-siding"
ls -la
git add -A
git commit -m "Initial siding cut calculator"
git push origin main
```

## Notes

- Siding panels: 9" tall × 12' long (standard)
- Panels cut to fit wall height
- Openings subtracted from material calculation