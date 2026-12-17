# TAH portfolio v3 · Acceptance report

**17 December 2026** · [Live Overview](https://github.com/trananhhai2006?tab=overview) · [Design system](docs/DESIGN_SYSTEM.md) · [Automation run](https://github.com/trananhhai2006/trananhhai2006/actions/runs/50024865010)

## Scope and publication

The GitHub integration listed 13 owned repositories. All 10 public repositories are listed below. The other three entries were private. The audit checked their metadata, branch heads and root README.md availability. Their names and contents are excluded from this public report. No changes were made to them.

| Public repository | Change | Commit |
| --- | --- | --- |
| [trananhhai2006](https://github.com/trananhhai2006/trananhhai2006) | Daily workflow and generator | [`254624e171f9058394c5fdf65d5a88416ab85104`](https://github.com/trananhhai2006/trananhhai2006/commit/254624e171f9058394c5fdf65d5a88416ab85104) |
| [trananhhai2006](https://github.com/trananhhai2006/trananhhai2006) | Automated analytics and snake | [`f9487e59d69b7667e9225386c03dd82922601d33`](https://github.com/trananhhai2006/trananhhai2006/commit/f9487e59d69b7667e9225386c03dd82922601d33) |
| [trananhhai2006](https://github.com/trananhhai2006/trananhhai2006) | Profile, design system, banners and cards | [`cd16a0dbe26fca0af7df93edbe2117dc1a6e0ffa`](https://github.com/trananhhai2006/trananhhai2006/commit/cd16a0dbe26fca0af7df93edbe2117dc1a6e0ffa) |
| [trananhhai2006](https://github.com/trananhhai2006/trananhhai2006) | Narrow-screen cards | [`ab4c4cda6d5d25fde3f59f5106f8b7410e44b27d`](https://github.com/trananhhai2006/trananhhai2006/commit/ab4c4cda6d5d25fde3f59f5106f8b7410e44b27d) |
| [trananhhai2006](https://github.com/trananhhai2006/trananhhai2006) | Responsive diagrams and GitHub link markup | [`85f0a8f58284efdf8eadc091c0a298b879a2b3cf`](https://github.com/trananhhai2006/trananhhai2006/commit/85f0a8f58284efdf8eadc091c0a298b879a2b3cf) |
| [SafeTruckVision](https://github.com/trananhhai2006/SafeTruckVision) | README.md | [`80239e6ab39d39d6d649d534d2ac3674e4e2a9ed`](https://github.com/trananhhai2006/SafeTruckVision/commit/80239e6ab39d39d6d649d534d2ac3674e4e2a9ed) |
| [DM26-12-Bosch-Defect-Detection](https://github.com/trananhhai2006/DM26-12-Bosch-Defect-Detection) | README.md | [`344463b4a2694d7f287066f3f313343b5f01e168`](https://github.com/trananhhai2006/DM26-12-Bosch-Defect-Detection/commit/344463b4a2694d7f287066f3f313343b5f01e168) |
| [ML11-Electricity-Forecasting](https://github.com/trananhhai2006/ML11-Electricity-Forecasting) | README.md | [`95eab2198899647535bc97a23b618d6b0c137e5e`](https://github.com/trananhhai2006/ML11-Electricity-Forecasting/commit/95eab2198899647535bc97a23b618d6b0c137e5e) |
| [AgriLeaf-Potato-Disease](https://github.com/trananhhai2006/AgriLeaf-Potato-Disease) | README.md | [`d0e467bcdd20a5053a1a2a62379613d5964868a7`](https://github.com/trananhhai2006/AgriLeaf-Potato-Disease/commit/d0e467bcdd20a5053a1a2a62379613d5964868a7) |
| [EduGrade-AI](https://github.com/trananhhai2006/EduGrade-AI) | README.md | [`2c0d0b12626ea486354782255476c1ddc9c62e9f`](https://github.com/trananhhai2006/EduGrade-AI/commit/2c0d0b12626ea486354782255476c1ddc9c62e9f) |
| [English_App_Backend](https://github.com/trananhhai2006/English_App_Backend) | README.md | [`3266528fc0ed25f2c2c8095f81520223f0c8c30c`](https://github.com/trananhhai2006/English_App_Backend/commit/3266528fc0ed25f2c2c8095f81520223f0c8c30c) |
| [ASR_model](https://github.com/trananhhai2006/ASR_model) | README.md | [`6687970aa36f8fca8856aecd3f051c69138149d1`](https://github.com/trananhhai2006/ASR_model/commit/6687970aa36f8fca8856aecd3f051c69138149d1) |
| [RAG_LLCT](https://github.com/trananhhai2006/RAG_LLCT) | README.md | [`92cc390f2646755fb831ac06cca667a5a6a703f8`](https://github.com/trananhhai2006/RAG_LLCT/commit/92cc390f2646755fb831ac06cca667a5a6a703f8) |
| [bigdata](https://github.com/trananhhai2006/bigdata) | readme.md | [`023db036994f5c495c5635fedfa5ef29c2c3b0d7`](https://github.com/trananhhai2006/bigdata/commit/023db036994f5c495c5635fedfa5ef29c2c3b0d7) |

Each project keeps its Vietnamese material below the English overview. The previous linked banner was replaced. The rest of each earlier README was compared verbatim with its new suffix. The V2 profile is [preserved in history](https://github.com/trananhhai2006/trananhhai2006/blob/6dc667005f1245c5cc1cce75507d32a2de9fc1b7/README.md). The original portfolio assets remain addressable. Project code, model files, data, experimental logs, visibility and the account photo were outside the change set.

## Design and evidence

- [TAH mark](assets/branding/tah-v3.svg), branded footer, large and narrow heroes, nine repository banners, nine project cards with mobile versions, technical stack, workflow and research diagrams. Original SVG files use the palette in the design system.
- The forecast UI, Bosch AP/MCC plot and English Learning launch screen come from existing project material. The Bosch plot compares the unsupervised baselines and random selection. It does not illustrate the supervised RF result. No demo was fabricated for the six other projects.
- Bosch uses the 1% **test** comparison in §8.2. Electricity uses the final test MAE and interval coverage, alongside the separate walk-forward evaluation. ASR reports the first three training losses, without inferring recognition quality. SafeTruckVision is a research prototype. AgriLeaf is at the planning stage.
- Timeline dates are GitHub repository creation dates. The timeline does not infer personal ownership, release status or work experience from those dates. The stack lists evidenced tools only.

## Automation

[activity.yml](.github/workflows/activity.yml) runs [activity.py](scripts/activity.py) daily at 01:23 UTC, on manual dispatch and on main-branch pushes that change the generator or workflow. The push-triggered run **50024865010** concluded **success** and published six SVGs. The first scheduled refresh and manual dispatch were not independently observed. GitHub controls the exact start time.

The workflow uses the built-in job token with only contents write access. Public REST metadata provides repository counts and primary languages. GitHub's public contributions calendar supplies day counts. The script parses every SVG before publication. A failed fetch leaves the last committed files available. Contribution streaks are bounded by the calendar window. No personal token or third-party chart endpoint is required.

## Verification

- Read back the ten public READMEs through GitHub and compared them to the intended contents. All nine project pages returned rendered README HTML with the new branding.
- Validated all published V3 SVGs as XML. The HTTP checks covered the rendered project images, design files and six external references across Kaggle, UCI, DOI and Drive. The final set of 55 HTTP checks passed. Three additional mobile diagrams were read back through GitHub and parsed separately.
- Checked relative file links against branch trees, explicit section IDs against the Markdown and profile navigation against the browser DOM. No legacy username was found in the ten READMEs or by the Markdown search. Local service URLs describe development environments and were not started. HTTP success does not establish access to restricted downloads.
- A pattern scan of the published READMEs found no common live token or private-key formats. The data-pipeline guide retains its documented local example credentials. Never reuse those defaults for a public deployment. This is a documentation check, not an audit of repository history or application security.
- Chrome headless loaded [Overview](https://github.com/trananhhai2006?tab=overview) in light and dark modes at 1440 × 1000 and 390 × 844. All 20 README images had positive intrinsic width in each test, all nine project image links matched their repositories and all 16 picture elements selected the intended source. No page-level horizontal overflow was observed. This used browser emulation, not a physical phone. The default profile URL briefly served an older cached card layout during rollout.

### Browser captures

The screenshots show the published README region without the surrounding account details.

| View | Light | Dark |
| --- | --- | --- |
| Desktop | [Hero and research](docs/screenshots/light1440.jpg) | [Hero and research](docs/screenshots/dark1440.jpg) |
| Mobile | [Hero and research](docs/screenshots/light390.jpg) | [Hero and research](docs/screenshots/dark390.jpg) |
| Project cards | [Desktop](docs/screenshots/light1440-card.jpg) | [Mobile](docs/screenshots/dark390-card.jpg) |

## Remaining account actions

The connected tools did not expose account profile edits or pin management. The existing avatar is unchanged.

1. Open [Public profile settings](https://github.com/settings/profile). Enter the fields below and select **Update profile**.
2. Open the [profile](https://github.com/trananhhai2006), choose **Customize your pins** and select SafeTruckVision, DM26-12-Bosch-Defect-Detection, ML11-Electricity-Forecasting, AgriLeaf-Potato-Disease, EduGrade-AI and English_App_Backend. Save the selection.

| Field | Requested value |
| --- | --- |
| Name | Tran Anh Hai |
| Company | Thuyloi University |
| Location | Ho Chi Minh City, Vietnam |
| Bio | AI & Data Science Student \| Machine Learning · Computer Vision · AI Engineering |

The experiment results are drawn from project records. No training, model evaluation, service deployment or dataset download was performed during this documentation update.
