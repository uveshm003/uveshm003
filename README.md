<!--
  Uvesh Menpur · GitHub profile README (github.com/uveshm003/uveshm003)

  RULE: every claim is a number or a link. If it can't be checked (closed-source work), say so.
  Positioning (job search, from Nov 2026): Flutter and native Android engineer who owns features
  end to end. The hardware work stays, but it's never the headline.

  Order: intro → numbers → proof of work → what maintainers said → payments → also built
         → how I work → stack → contact.

  MAINTENANCE
    - The two PR badges count themselves (shields.io issue search). Nothing to update.
    - "20+ projects" and the "All merged PRs" list don't. Regenerate the list from:
        gh search prs --author uveshm003 --merged --limit 300 --json url,title,repository -- -user:uveshm003
      Project count: pipe the same command to  jq '[.[].repository.nameWithOwner] | unique | length'
    - Anchor numbers (modules, tests, ADRs, merged PRs) come from its repo. Recheck when you touch them.
    - Update "Numbers last checked" at the bottom whenever you change a number.
    - When the job search ends, remove the "Open to" line and the first sentence of "Get in touch".
    - The previous README is kept in archive/.
-->

# Hi, I'm Uvesh 👋

**Flutter and native Android engineer.** I own features end to end: the problem, the flow, the build, the release, and what the numbers say afterwards.

I'm the primary developer of SyncIT at Halma India, a cross-platform Flutter product I took from proof of concept to production. Before that I shipped 12+ subscription apps on five platforms. In my own time I build Android apps in Kotlin and Jetpack Compose, and fix bugs in open-source Dart, Flutter and Kotlin projects.

**Open to:** product or feature ownership roles in Flutter or native Android · Bengaluru, Hyderabad, Pune, Mumbai, Ahmedabad or remote

📫 [Email](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshm003.github.io/)

## 📊 In numbers

| | What it is | Proof |
| --- | --- | --- |
| <a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Amerged%20-user%3Auveshm003&label=merged&color=0E7C6B&labelColor=0B1F2A&style=for-the-badge" alt="Merged pull requests, live count" /></a> | Pull requests merged into 20+ open-source projects, including GRDB.swift, dart_style, Riverpod and OpenTelemetry Kotlin | [Every PR](https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests) |
| **5 → 1** | Older Sensit apps retired and replaced by SyncIT, which I took from proof of concept to production | [SyncIT](https://sensit-tech.com/gas-leak-detection-software/) |
| **12+** | Subscription apps I shipped at Kaymatech on Android, iOS, macOS, Windows and Linux, averaging 4,000–5,000 installs each | Closed source |
| **5–6%** | Average premium conversion across those apps | Closed source |
| **~99%** | Less manual production effort after a settings tool I proposed and built | Internal |
| **30–35%** | Faster SyncIT after I reworked its database schema and queries | Internal |
| **27 · 240+ · 11** | Gradle modules, tests and architecture decision records in Anchor, my own Android app | [Repo](https://github.com/uveshm003/anchor-android) |

## 🔍 Proof of work

### SyncIT · Halma India (Sensit Technologies) · 2025 – present

`Flutter` `Android · iOS · Windows` `Primary developer in a 25–30 person team across India, the USA and Italy`

[SyncIT](https://sensit-tech.com/gas-leak-detection-software/) is Sensit's platform for its gas-detection instruments, used by utilities, firefighters and hazmat teams.

- **Took it from proof of concept to production** and replaced 5 older apps with one product in two tiers, Lite and Plus, built from one Melos monorepo.
- **Built the offline-first data layer:** an ObjectBox store with two-way cloud sync that reconciles on reconnect, so the app keeps working in the field without signal.
- **Made it 30–35% faster** by reworking the database schema and queries, then built the data-heavy screens on top: live charts, Gantt timelines and multi-template reports.
- **Spotted a production bottleneck and removed it.** I proposed and built a settings tool that writes 50 settings to three instruments automatically. With the firmware team, it cut manual production effort by about 99%.
- **Own the releases** on all three platforms through Azure DevOps, and plan the team's work in Wrike: I write, size and assign tasks and track them to release.
- **Brought AI tooling into the team:** a custom LLM agent harness and n8n automations the team uses, plus the BMAD and GSD workflows. I also mentor juniors on the codebase.

<sub>Closed source, so there's no code to link. I'm happy to walk through the architecture in an interview.</sub>

### Kaymatech · 2025

`Flutter` `Android · iOS · macOS · Windows · Linux`

- **Shipped 12+ subscription apps** on all five platforms, averaging 4,000–5,000 installs and a 5–6% premium conversion rate.
- **Built Windows in-app purchases from scratch:** I designed the company's Windows purchase infrastructure and built its whole Windows portfolio.
- **Ran a web-purchase experiment** on two products when RevenueCat added web support.

<sub>Closed source.</sub>

### ⚓ Anchor · my own Android app

<p align="left">
  <a href="https://github.com/uveshm003/anchor-android/releases"><img alt="Latest pre-release" src="https://img.shields.io/github/v/release/uveshm003/anchor-android?include_prereleases&label=pre-release&color=0E7C6B&style=flat-square" /></a>
  <a href="https://github.com/uveshm003/anchor-android/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/uveshm003/anchor-android/ci.yml?branch=main&label=CI&style=flat-square" /></a>
</p>

`Kotlin` `Jetpack Compose` `On-device only`

Tap your phone on an NFC sticker or a QR code to start a focus mode that blocks the apps you choose. To end it, you walk back and tap the anchor again. I own it from the brief to the releases.

- **Shipped:** the [v0.2.0 pre-release](https://github.com/uveshm003/anchor-android/releases), with modes, app blocking, NFC and QR anchors, lost-anchor recovery and emergency unlock.
- **Planned in the open:** a [product brief](https://github.com/uveshm003/anchor-android/blob/main/docs/PROJECT_BRIEF.md), [11 architecture decision records](https://github.com/uveshm003/anchor-android/tree/main/docs/adr) and [30 merged PRs](https://github.com/uveshm003/anchor-android/pulls?q=is%3Apr+is%3Amerged).
- **Built to grow:** 27 Gradle modules on shared convention plugins, with Hilt, Room, DataStore and WorkManager, plus baseline profiles and benchmarks.
- **Tested:** 240+ tests, including Roborazzi screenshot tests.
- **Private by design:** the app has no INTERNET permission, and [a build check](https://github.com/uveshm003/anchor-android/blob/main/build-logic/convention/src/main/kotlin/io/github/uveshm003/anchor/buildlogic/NoInternetPermission.kt) fails CI if any dependency tries to add one.

**Next:** [Unreel](https://github.com/uveshm003/unreel-android) blocks Instagram Reels and YouTube Shorts while DMs, search and normal videos keep working. Its brief and roadmap are public, and the first features are in open PRs.

### 🔧 Open source

<p align="left">
  <a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Amerged%20-user%3Auveshm003&label=merged%20upstream&color=0E7C6B&labelColor=0B1F2A&style=for-the-badge" alt="Merged upstream, live count" /></a>
  <a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Aopen+-user%3Auveshm003&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Aopen%20-user%3Auveshm003&label=open&color=8E3B8A&labelColor=0B1F2A&style=for-the-badge" alt="Open upstream, live count" /></a>
</p>

I pick open, confirmed issues, reproduce the bug on the main branch first, and send one fix per PR with a test. A PR only counts here once a maintainer merges it.

| Project | Merged fix |
| --- | --- |
| [GRDB.swift](https://github.com/groue/GRDB.swift) <sub>8k+ ★</sub> | [Ignore interruptions when entering read-only mode](https://github.com/groue/GRDB.swift/pull/1900), [shipped in v7.12.1](https://github.com/groue/GRDB.swift/pull/1900#issuecomment-7275277934) |
| [dart_style](https://github.com/dart-lang/dart_style) <sub>the Dart formatter</sub> | [Don't crash on a doc comment in a for-loop header](https://github.com/dart-lang/dart_style/pull/1926) |
| [OpenTelemetry Kotlin](https://github.com/open-telemetry/opentelemetry-kotlin) | [Fall back to the default config when a configurator throws](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1661) · [Report the first baggage entry dropped by the limit](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1698) · [Return false from `Scope.detach()` when out of order](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1699) |
| [Riverpod](https://github.com/rrousselGit/riverpod) | [Allow build 5 in riverpod_generator](https://github.com/rrousselGit/riverpod/pull/4945) · [Make the AsyncValueIsLoadingException constructor public](https://github.com/rrousselGit/riverpod/pull/4944) |
| [Serverpod](https://github.com/serverpod/serverpod) | [Skip error reporting on an already closed method-stream websocket](https://github.com/serverpod/serverpod/pull/5905) |
| [Bloc](https://github.com/felangel/bloc) | [bloc_lint: don't split digits in `prefer_file_naming_conventions`](https://github.com/felangel/bloc/pull/4910) |
| [Dart Frog](https://github.com/dart-frog-dev/dart_frog) | [Restore the terminal before closing stdin in `dart_frog dev`](https://github.com/dart-frog-dev/dart_frog/pull/2006) |
| [shelf](https://github.com/dart-lang/shelf) | [shelf_static: ignore invalid If-Modified-Since headers](https://github.com/dart-lang/shelf/pull/557) |
| [AntennaPod](https://github.com/AntennaPod/AntennaPod) | [Mark skipped episodes as played again](https://github.com/AntennaPod/AntennaPod/pull/8950) |
| [BitChord](https://github.com/kushagrasinghx/BitChord) <sub>8k+ ★</sub> | 4 player and lyrics fixes, including [the outside shuffle buttons](https://github.com/kushagrasinghx/BitChord/pull/1554) |

<details>
<summary><b>All merged PRs, by project</b></summary>

- **[agntcy/dir](https://github.com/agntcy/dir)** · [Warn when runtime.adapter.type is ignored](https://github.com/agntcy/dir/pull/2534) · [Name the server address in connection errors](https://github.com/agntcy/dir/pull/2535)
- **[alessonqueirozdev-hub/flutter_notemus](https://github.com/alessonqueirozdev-hub/flutter_notemus)** · [Read and write the common/cut time symbol](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/66) · [Read isFreeTime and additiveGroups from JSON](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/67) · [Warn on the last four silent MusicXML cases](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/70)
- **[AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod)** · [Mark skipped episodes as played again](https://github.com/AntennaPod/AntennaPod/pull/8950)
- **[dart-frog-dev/dart_frog](https://github.com/dart-frog-dev/dart_frog)** · [Restore the terminal before closing stdin in dev](https://github.com/dart-frog-dev/dart_frog/pull/2006)
- **[dart-lang/dart_style](https://github.com/dart-lang/dart_style)** · [Don't crash on a doc comment in a for loop header](https://github.com/dart-lang/dart_style/pull/1926)
- **[dart-lang/ecosystem](https://github.com/dart-lang/ecosystem)** · [Accept empty check lists in bin/health.dart](https://github.com/dart-lang/ecosystem/pull/486)
- **[dart-lang/shelf](https://github.com/dart-lang/shelf)** · [shelf_static: ignore invalid If-Modified-Since headers](https://github.com/dart-lang/shelf/pull/557)
- **[dart-lang/tools](https://github.com/dart-lang/tools)** · [Fix :empty and :blank matching the wrong elements](https://github.com/dart-lang/tools/pull/2734) · [Print `||` in `UnionSelector.toString()`](https://github.com/dart-lang/tools/pull/2735)
- **[felangel/bloc](https://github.com/felangel/bloc)** · [Don't split digits in `prefer_file_naming_conventions`](https://github.com/felangel/bloc/pull/4910)
- **[groue/GRDB.swift](https://github.com/groue/GRDB.swift)** · [Ignore interruptions when entering the read-only mode](https://github.com/groue/GRDB.swift/pull/1900)
- **[juliansteenbakker/mobile_scanner](https://github.com/juliansteenbakker/mobile_scanner)** · [Opt in to experimental CameraX APIs so lintDebug passes](https://github.com/juliansteenbakker/mobile_scanner/pull/1852)
- **[kevmoo/analytica.dart](https://github.com/kevmoo/analytica.dart)** · [Ignore directives mentioned in doc comments in CommentDirectiveParser](https://github.com/kevmoo/analytica.dart/pull/205)
- **[kushagrasinghx/BitChord](https://github.com/kushagrasinghx/BitChord)** · [Outside shuffle buttons use the app's shuffle, not ExoPlayer's](https://github.com/kushagrasinghx/BitChord/pull/1554) · [Treat KuGou's "纯音乐，请欣赏" notice as no lyrics](https://github.com/kushagrasinghx/BitChord/pull/898) · [Point the swipe hint the way the swipe skips](https://github.com/kushagrasinghx/BitChord/pull/905) · [Setting to hide the output / Listen Together pill](https://github.com/kushagrasinghx/BitChord/pull/906)
- **[leancodepl/marionette_mcp](https://github.com/leancodepl/marionette_mcp)** · [Time out connect when the VM service stops answering](https://github.com/leancodepl/marionette_mcp/pull/143)
- **[leancodepl/patrol](https://github.com/leancodepl/patrol)** · [Document the --ios option for iOS Simulator runs](https://github.com/leancodepl/patrol/pull/3327) · [Resolve dependencies in gen_from_schema](https://github.com/leancodepl/patrol/pull/3330)
- **[open-telemetry/opentelemetry-kotlin](https://github.com/open-telemetry/opentelemetry-kotlin)** · [Use the default config when a tracer or logger configurator throws](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1661) · [Report the first baggage entry dropped by the 180-entry limit](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1698) · [Return false from Scope.detach() when it is out of order](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1699)
- **[rrousselGit/freezed](https://github.com/rrousselGit/freezed)** · [Enable freezed_lint in the Freezed example](https://github.com/rrousselGit/freezed/pull/1383)
- **[rrousselGit/riverpod](https://github.com/rrousselGit/riverpod)** · [Make the AsyncValueIsLoadingException constructor public](https://github.com/rrousselGit/riverpod/pull/4944) · [Allow build 5 in riverpod_generator](https://github.com/rrousselGit/riverpod/pull/4945)
- **[schultek/jaspr](https://github.com/schultek/jaspr)** · [Render an infinite animation count as `infinite`](https://github.com/schultek/jaspr/pull/1020)
- **[serverpod/serverpod](https://github.com/serverpod/serverpod)** · [Skip error reporting when sending on an already closed method stream websocket](https://github.com/serverpod/serverpod/pull/5905)
- **[simolus3/drift](https://github.com/simolus3/drift)** · [Remove comma after moved insert mode argument](https://github.com/simolus3/drift/pull/3890)
- **[SirusCodes/Heartry](https://github.com/SirusCodes/Heartry)** · [Keep changelog dialog buttons visible on narrow screens](https://github.com/SirusCodes/Heartry/pull/18) · [Wait for shared images to be written before sharing](https://github.com/SirusCodes/Heartry/pull/19)
- **[VeryGoodOpenSource/very_good_test_runner](https://github.com/VeryGoodOpenSource/very_good_test_runner)** · [Parse test events split across stdout chunks](https://github.com/VeryGoodOpenSource/very_good_test_runner/pull/66)

</details>

The [open ones](https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Aopen+-user%3Auveshm003&type=pullrequests) include PRs to Flutter, Kotlin's Dokka, and dart-lang's http, test and dartdoc.

### 💬 What maintainers said

> "Thanks for tracking this down and putting together a clean fix with solid regression tests!"
> <br/>— kevmoo, on [analytica.dart#205](https://github.com/kevmoo/analytica.dart/pull/205#pullrequestreview-6045811975)

> "Nice fix, thanks for the thorough testing notes. Exactly what #2532 asked for. The interceptor approach is a much nicer call than touching ~115 wrap sites, and the error-handling details are right."
> <br/>— tkircsi, on [agntcy/dir#2535](https://github.com/agntcy/dir/pull/2535#pullrequestreview-6023082578)

> "This is a careful first PR. It closes #64 as specified, and goes a bit further…"
> <br/>— alessonqueirozdev-hub, on [flutter_notemus#66](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/66#pullrequestreview-6021086566)

> "That's perfect 👍 Thank you very much!"
> <br/>— groue, on [GRDB.swift#1900](https://github.com/groue/GRDB.swift/pull/1900#issuecomment-7273436736)

> "Very nice, thank you!"
> <br/>— munificent, on [dart_style#1926](https://github.com/dart-lang/dart_style/pull/1926#pullrequestreview-6121303129)

### Earlier work

- **SMX Drives** · freelance · 2026 · [Google Play](https://play.google.com/store/apps/details?id=com.smx.app) · [App Store](https://apps.apple.com/us/app/smx-drives/id6759551598)<br/>A rider's app for an EV motor controller, with live telemetry, ride modes, diagnostics and over-the-air firmware updates. I built it and shipped it to both stores.
- **Kody Technolabs** · 2023 – 2025<br/>TakeProfit, a subscription crypto-analytics app, and the Xandria eBook and audiobook MVP, each built in a team of four. Also the Flutter apps for two commercial robots: [Odigo](https://kodyrobots.com/), shown at GITEX 2024 and now running in LuLu Mall, DLF Mall and Jio World Drive, and Dasher, where I was primary developer of the advertisement panel.

## 💳 Payments and subscriptions

Money moves through a lot of what I've shipped:

- **Subscriptions:** 12+ apps on RevenueCat with a 5–6% premium conversion rate.
- **Windows in-app purchases**, designed and built from scratch.
- **Web purchases:** a two-product experiment when RevenueCat added web support.
- **Server-verified payments:** Razorpay payments checked on the server in [QuickServe](https://github.com/uveshm003/quickserve).
- **A subscription product:** TakeProfit, a crypto-analytics app.

## 🧪 Also built

| Project | What it is | Built with |
| --- | --- | --- |
| [AI Dev Toolkit](https://github.com/uveshm003/ai-dev-toolkit) <img src="https://img.shields.io/github/stars/uveshm003/ai-dev-toolkit?style=flat-square&color=C98A12&label=%E2%98%85" alt="GitHub stars" /> | A ranked guide to skills, plugins, MCP servers and workflows for AI coding agents, with install commands | Markdown |
| [QuickServe](https://github.com/uveshm003/quickserve) | A two-sided home-services marketplace with queue-based order dispatch and server-verified payments | Flutter · Spring Boot · MySQL · Redis · Razorpay · SQS |
| [Mosaic](https://github.com/uveshm003/mosaic) | The platform behind [my portfolio](https://uveshm003.github.io/). Content is edited in a CMS and published as static pages, and every deploy is checked for accessibility, keyboard use and performance first. | Next.js · Payload · Postgres · Cloudflare Workers · Playwright |
| [Encore](https://github.com/uveshm003/encore) | An offline audio studio: strip the vocal on-device, sing over the backing, then mix and export | Flutter · ONNX Runtime |

More in [my repositories](https://github.com/uveshm003?tab=repositories), including [Cairn](https://github.com/uveshm003/cairn), [Clearing](https://github.com/uveshm003/clearing), [SpeakUp](https://github.com/uveshm003/speakup) and [DevAccess](https://github.com/uveshm003/devaccess).

## 🧭 How I work

- **Brief before code.** I write down the problem, who it's for and what "done" means before I build. Example: [Anchor's product brief](https://github.com/uveshm003/anchor-android/blob/main/docs/PROJECT_BRIEF.md).
- **Decisions on paper.** Big calls get an architecture decision record, so the reasoning outlives the meeting. [Anchor has 11](https://github.com/uveshm003/anchor-android/tree/main/docs/adr).
- **Promises become build checks.** If the product promises something, CI enforces it. Anchor's build fails if anything adds the INTERNET permission.
- **Small, reviewable PRs.** One fix per PR, with a test that fails without it. [Every merged PR is public](https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests).
- **AI-assisted, human-owned.** I use Claude Code every day with my own skills, hooks and MCP servers, and I review every change before it ships.

## 🧰 Stack

- **Flutter:** Dart · BLoC · Riverpod · Freezed · Drift · ObjectBox · Hive · Melos · platform channels
- **Native Android:** Kotlin · Jetpack Compose · Hilt · Room · DataStore · WorkManager · Coroutines and Flow · NFC · AccessibilityService
- **Payments:** RevenueCat · Razorpay · Windows in-app purchases
- **Quality and delivery:** Patrol · Robolectric · Turbine · Roborazzi · Kover · detekt · Azure DevOps · GitHub Actions
- **Also:** Swift · Spring Boot · Next.js · Postgres · Redis · BLE

## 🤝 Get in touch

If your team has a product or feature ownership role in Flutter or native Android, I'd love to hear about it. I also take on the occasional freelance project.

📫 [uveshmenpur.03@gmail.com](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshm003.github.io/)

<sub>Numbers last checked on 8 Dec 2026. The PR badges count themselves.</sub>
