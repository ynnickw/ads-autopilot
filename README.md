# Ads Autopilot

A free skill for Claude and other AI assistants. Find out why an ad costs more, check for wasted spend and review the next change before it goes live.

It works with [Adport](https://adport.dev), another ads connector, or plain CSV exports.

## Try a search term audit without an account

From a clone of this repo, run the sample with Python 3.9 or later. No keys or dependencies needed.

```sh
python3 skills/ads-autopilot/scripts/search_terms.py examples/search-terms.csv --keywords examples/keywords.txt --campaign CRM
```

**Hold the exclusion.** In the [sample report](examples/search-terms.csv), four searches containing “free” cost €222 and brought in zero leads. But a blanket exclusion also blocks [an active keyword](examples/keywords.txt), “free crm trial”. Check the individual searches before excluding anything.

## What it does

| Ask for | You get |
| --- | --- |
| "Audit my Google Ads account" | Findings ordered by money, with the numbers behind them |
| "Why did our CPA go up?" | The link in the chain that moved: tracking, price, click rate, page or order value |
| "Find wasted search terms" | Words that cost money across many searches, checked against your keywords |
| "Plan a Meta campaign for this offer" | A brief, structure, tracking links and a launch checklist |
| "Review my accounts every Monday" | A recurring check that ends in one decision |

## Three modes

| Mode | What it may do |
| --- | --- |
| Watch | Read and report |
| Propose (default) | Prepare exact changes. You approve each one |
| Bounded | Apply small cuts, pauses or budget steps that you approved in advance, inside your limits |

In bounded mode, a script checks every change before it is applied: account, currency, protected campaigns, step size, evidence, changes per day, cooldown and an end date. Creating, starting or deleting campaigns and changing bidding, targeting or tracking always need you.

> [!IMPORTANT]
> The script is a check that the assistant runs. It cannot stop an assistant that skips it. Also set limits in your ad account or in Adport's policy settings.

## Install

**Claude Code**

```sh
claude plugin marketplace add ynnickw/ads-autopilot
claude plugin install ads-autopilot@ads-autopilot
```

Or copy `skills/ads-autopilot` to `~/.claude/skills/ads-autopilot`.

**Claude on the web or desktop**

Download [ads-autopilot.zip](https://github.com/ynnickw/ads-autopilot/releases/latest/download/ads-autopilot.zip) and upload it under **Plugins → Add → Upload plugin**. Code execution must be turned on.

**Other assistants**

The skill follows the open [Agent Skills](https://agentskills.io/specification) format. Copy the `skills/ads-autopilot` folder to the place where your assistant looks for skills.

## First run

> Use Ads Autopilot to audit my Google Ads account for the last 30 days. Show the three findings that cost the most. Do not change anything.

For repeat reviews, ask it to set up one account using the [example configuration](skills/ads-autopilot/assets/ads-autopilot.example.json). Start in watch mode. Review the saved `ads-autopilot.json` before the next run. Your assistant or an external scheduler has to start each run. Installing this skill grants no account access and starts no jobs.

## What is inside

| File | Content |
| --- | --- |
| [SKILL.md](skills/ads-autopilot/SKILL.md) | Which job needs what, and the rules |
| [diagnose.md](skills/ads-autopilot/references/diagnose.md) | Find the cause and decide |
| [autopilot.md](skills/ads-autopilot/references/autopilot.md) | Recurring runs, approvals and the ledger |
| [setup.md](skills/ads-autopilot/references/setup.md) | Goals, limits and the kill switch |
| [launch.md](skills/ads-autopilot/references/launch.md) | Campaign setup, tracking links and tests |
| [google-ads.md](skills/ads-autopilot/references/google-ads.md), [meta-ads.md](skills/ads-autopilot/references/meta-ads.md), [other-platforms.md](skills/ads-autopilot/references/other-platforms.md) | Platform checks |
| [scripts](skills/ads-autopilot/scripts) | Limits, ad math and search term analysis. Python, no dependencies, no network |

## Your data

The Python scripts work locally. Your assistant and connector may process anything you share with them. Remove personal details from exports and keep account settings and the change log in a private folder.

## Tests

```sh
python3 -m unittest discover -s tests
python3 tests/check_catalog.py ../Adport  # path to a checkout of ynnickw/adport
```

CI compares tool names with Adport’s main branch on pushes, pull requests and Mondays. To package a tagged version, run `git archive --format=zip --output=ads-autopilot.zip HEAD:skills ads-autopilot` and attach the ZIP to the GitHub release.

## Credits

Written from scratch. These open-source skills shaped our thinking and are worth reading: [claude-ads](https://github.com/AgriciDaniel/claude-ads) by Daniel Agrici, [marketingskills](https://github.com/coreyhaines31/marketingskills) by Corey Haines and [NotFair](https://github.com/nowork-studio/notfair-plugin).

Apache-2.0.
