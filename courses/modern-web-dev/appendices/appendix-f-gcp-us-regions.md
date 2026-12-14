| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|

# Appendix F: Google Cloud (`gcloud`) US Regions Reference

A quick reference of all US-based Google Cloud Platform (GCP) regions, their
physical locations, the closest major metropolitan areas, and links to official
Google Cloud documentation for choosing a region during deployment.

## US-Based `gcloud` Regions

| Region        | Physical Location             | Closest Major Cities                                          | Notes                                                  |
|---------------|-------------------------------|---------------------------------------------------------------|--------------------------------------------------------|
| `us-central1` | Council Bluffs, Iowa          | Omaha, NE; Des Moines, IA; Kansas City, MO                    | Low CO₂; Tier 1 pricing; broadest service availability |
| `us-east1`    | Moncks Corner, South Carolina | Charleston, SC; Savannah, GA; Charlotte, NC                   | Tier 1 pricing; popular East Coast default             |
| `us-east4`    | Ashburn, Northern Virginia    | Washington, D.C.; Baltimore, MD; Richmond, VA                 | Major East Coast network hub                           |
| `us-east5`    | Columbus, Ohio                | Columbus, OH; Cincinnati, OH; Cleveland, OH; Indianapolis, IN | Midwest coverage                                       |
| `us-south1`   | Dallas, Texas                 | Dallas–Fort Worth, TX; Austin, TX; Houston, TX                | Low CO₂; South-Central coverage                        |
| `us-west1`    | The Dalles, Oregon            | Portland, OR; Seattle, WA                                     | Low CO₂; Tier 1 pricing; popular West Coast default    |
| `us-west2`    | Los Angeles, California       | Los Angeles, CA; San Diego, CA; San Francisco, CA             | Southern California / Southwest coverage               |
| `us-west3`    | Salt Lake City, Utah          | Salt Lake City, UT; Denver, CO; Boise, ID                     | Mountain West coverage                                 |
| `us-west4`    | Las Vegas, Nevada             | Las Vegas, NV; Phoenix, AZ                                    | Southwest coverage                                     |

> **Tip for this course:** `us-central1`, `us-east1`, and `us-west1` are Tier 1
> pricing regions (lowest cost) and support virtually every Google Cloud service
> including Cloud Run, Cloud SQL, and Artifact Registry. Pick the one closest to
> you and your users.

## Helpful `gcloud` Commands

List all US regions available to your project directly from the terminal:

```bash
gcloud compute regions list --filter="name:us-*"
```

Set a default region for your local `gcloud` configuration (for example, `us-west1`):

```bash
gcloud config set compute/region us-west1
gcloud config set run/region us-west1
```

## Relevant Google Cloud Documentation

| Topic                             | Link                                                                                                                                               | What it covers                                                              |
|-----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| Global Locations Map              | [cloud.google.com/about/locations](https://cloud.google.com/about/locations)                                                                       | Interactive map of all Google Cloud regions, zones, and available products  |
| Compute Engine Regions & Zones    | [cloud.google.com/compute/docs/regions-zones](https://cloud.google.com/compute/docs/regions-zones)                                                 | Authoritative table of region codes, zones, and hardware availability       |
| Region Picker                     | [cloud.withgoogle.com/region-picker](https://cloud.withgoogle.com/region-picker/)                                                                  | Interactive tool to choose a region by latency, price, and carbon footprint |
| Cloud Run Locations               | [cloud.google.com/run/docs/locations](https://cloud.google.com/run/docs/locations)                                                                 | Regions supported by Cloud Run and Tier 1 vs. Tier 2 pricing                |
| Cloud SQL (PostgreSQL) Locations  | [cloud.google.com/sql/docs/postgres/locations](https://cloud.google.com/sql/docs/postgres/locations)                                               | Regions supporting managed PostgreSQL instances                             |
| Artifact Registry Locations       | [cloud.google.com/artifact-registry/docs/repositories/repo-locations](https://cloud.google.com/artifact-registry/docs/repositories/repo-locations) | Single-region and multi-region (`us`) Docker image repository locations     |
| Region Carbon Footprint           | [cloud.google.com/sustainability/region-carbon](https://cloud.google.com/sustainability/region-carbon)                                             | Carbon-free energy percentage and CO₂ intensity for each GCP region         |
| `gcloud compute regions` CLI Docs | [cloud.google.com/sdk/gcloud/reference/compute/regions](https://cloud.google.com/sdk/gcloud/reference/compute/regions)                             | Command reference for listing and describing regions with `gcloud`          |

| [← Course Overview](../modules/0-course-overview-sheet.md) |
|:----------------------------------------------------------:|
