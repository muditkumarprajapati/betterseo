# Local SEO Reference

Grounded in [Google Business Profile Guidelines](https://support.google.com/business/answer/3038177) and [Schema.org/LocalBusiness](https://schema.org/LocalBusiness).

## 1. NAP Consistency

- **Name, Address, Phone (NAP)** must be identical across the website footer, Contact page, JSON-LD `LocalBusiness` schema, and external directories (Google Business Profile, Apple Business Connect, Bing Places).
- Render NAP as crawlable HTML text (not inside images).

## 2. `LocalBusiness` JSON-LD

Use the most specific Schema.org subtype (`Restaurant`, `MedicalClinic`, `LegalService`, `HomeAndConstructionBusiness`, etc.) with:
- `name`, `url`, `telephone`, `image`
- `address` (`PostalAddress` with `streetAddress`, `addressLocality`, `addressRegion`, `postalCode`, `addressCountry`)
- `geo` (`GeoCoordinates` with `latitude`, `longitude`)
- `openingHoursSpecification`
- `sameAs` (links to verified social/directory profiles)

## 3. Location Pages

- For multi-location businesses, create dedicated, unique landing pages per location (`/locations/austin-tx`) with local team info, services, directions, and embedded map—never duplicate thin doorway pages with only city names swapped.
