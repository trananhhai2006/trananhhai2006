# TAH · Visual system v3

The TAH mark shares the crossbar rhythm of a circuit trace. The cyan A is the focal point. Use the mark on navy with at least one stroke width of padding.

| Role | Color |
| --- | --- |
| Canvas, light text contrast | Deep Navy `#080F20` |
| Secondary surface | Navy Blue `#172554` |
| Emphasis on light | Indigo `#4338CA` |
| Emphasis on dark | Electric Cyan `#22D3EE` |
| Secondary text on dark | Slate `#94A3B8` |
| Paper and reversed type | White `#F8FAFC` |

## Layout and accessibility

- Hero and banners use a fixed navy ground. The narrow hero stacks the slogan. Project summaries, workflow and expertise respond to the system color scheme.
- Use Arial or a sans-serif fallback. Keep outcomes and study status separate. Provide meaningful alt text, direct repository links and a plain text fallback for live statistics.
- Motion is decorative. The traces and contribution snake move only when the browser reports no preference for reduced motion.
- The artwork is original SVG. Project screenshots and research plots remain at their source. Keep original figures intact.
- Publish visual revisions with new versioned filenames. Keep `portfolio/` for older links.

## Public activity

Run `python scripts/activity.py` on Python 3.10+ or use the Actions manual trigger on main. The daily schedule is 01:23 UTC. A push changing the workflow or generator also triggers a refresh. The only write scope is repository contents. No personal token is required.

The generator uses public GitHub REST repository metadata and the public contributions calendar including its displayed dates. Counts cover non-fork public repositories including this profile. A language gets one count per repository where GitHub lists it as primary. Repositories without a primary language are excluded from this breakdown.

The streak counts consecutive nonzero calendar days ending today, or yesterday if today is still empty, bounded by the displayed window. The graph scales opacity by the square root of the daily count relative to the peak. The snake follows the calendar in alternate column directions. It is decorative. Automated commits and third-party dependencies can affect the data GitHub displays.

All six files are generated and parsed before publication. On fetch or validation failure the last committed snapshot stays visible. A failed job should be investigated in Actions, especially if GitHub changes the calendar markup.
