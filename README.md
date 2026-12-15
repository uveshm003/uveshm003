<!--
  Uvesh Menpur · GitHub profile README (github.com/uveshm003/uveshm003)

  RULE: every claim is a number or a link. If it can't be checked (closed-source work), say so.
  VOICE: written the way Uvesh writes. First person, short and direct, "&" is fine, a little playful.
         Emoji: one per "##" heading plus the "Right now" list, nothing more (user, 9 Dec 2026).
         No bold slogans at the start of bullets, no em dashes.
  ONE OWN APP: feature Anchor only. Never show Anchor and Unreel together (user rule, 8 Dec 2026).
  Positioning (job search, from Nov 2026): Flutter and native Android engineer who owns features.
  The hardware work stays, but it's never the headline.

  LIVE NUMBERS
    - .github/workflows/refresh.yml runs assets/refresh.py every morning (or by hand from the
      Actions tab). It rewrites everything between each "auto:NAME" and "/auto:NAME" comment pair:
      both charts, the merged PR count & list, Anchor's release, module, test & decision-record
      counts, and the date at the bottom. Don't edit inside the markers, and keep the markers.
    - A PR title that reads badly in the list gets a fix in TITLES in assets/refresh.py.
    - The work tiles in the first chart are closed-source numbers, typed by hand in
      assets/charts.py. Its colours are checked for contrast and colour blindness.
    - The two PR badges come straight from shields.io.

  MAINTENANCE
    - The highlights table under "Open source" is picked by hand.
    - When the job search ends, remove the "Open to" line, the first "Right now" item
      and the first sentence of "Say hi".
    - The previous README is kept in archive/.
-->

# Hi, I'm Uvesh 👋

I build Flutter & native Android apps, and I like owning a feature end to end. Deciding what to build, shipping it, then going back to check if it actually worked.

Currently I'm the primary developer of SyncIT at Halma India, which I took from a proof of concept to production. Before that I shipped 12+ subscription apps on five platforms. In my free time I build Android apps in Kotlin & Compose, and fix bugs in the open-source libraries I use.

**Open to** product or feature ownership roles on a mobile team (Flutter, native Android or both). Bengaluru, Hyderabad, Pune, Mumbai, Ahmedabad or remote.

[Email](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshm003.github.io/)

## 📊 By the numbers

<!-- auto:numbers-chart -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg" />
  <img src="assets/numbers-light.svg" alt="50 PRs merged upstream across 31 projects. 12+ subscription apps shipped at Kaymatech on five platforms, with 5 to 6% premium conversion. 5 older apps replaced by SyncIT at Halma India. SyncIT 30 to 35% faster after a schema and query rework. About 99% less manual production work from a settings tool I pitched." />
</picture>
<!-- /auto:numbers-chart -->

<sub>The open-source PRs are [all public](https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests). The work numbers come from closed-source apps, so no links for those, but I'm happy to walk you through any of them.</sub>

## 💼 Work

### SyncIT at Halma India (Sensit Technologies)

*2025 to now · Flutter on Android, iOS & Windows · primary developer in a 25–30 person team across India, the USA & Italy*

[SyncIT](https://sensit-tech.com/gas-leak-detection-software/) connects Sensit's gas-detection instruments to the utilities, firefighters & hazmat teams who use them. I've been on it since it was just a proof of concept.

- Took it to production and replaced 5 older apps with it. Two tiers (Lite & Plus), both built from one Melos monorepo.
- Built the offline-first data layer. Data lives in ObjectBox on the device and syncs both ways with the cloud once the connection is back, since field sites rarely have good signal.
- Reworked the schema & queries, which made the app 30–35% faster. Then built the heavy screens on top, like live charts, Gantt timelines & reports.
- Production used to set 50 instrument settings by hand. I pitched a tool for it, built it with the firmware team, and that manual work dropped by about 99%.
- I handle releases on all three platforms through Azure DevOps, and plan the team's work in Wrike with our project & engineering managers.
- Got the team using AI tooling: a custom LLM agent harness, n8n automations, and the BMAD & GSD workflows. I also help juniors find their way around the codebase.

### Kaymatech

*2025 · Flutter on Android, iOS, macOS, Windows & Linux*

Shipped 12+ subscription apps across all five platforms. Each one averaged 4,000 to 5,000 installs, and around 5–6% converted to premium. There was no in-app purchase setup for Windows, so I designed one and then built the whole Windows lineup on it. When RevenueCat added web purchases, I ran the experiment on two of our products.

### Before that

- **SMX Drives** (freelance, 2026): a rider app for an EV motor controller, with live telemetry, ride modes, diagnostics & over-the-air firmware updates. I built it and shipped it on [Google Play](https://play.google.com/store/apps/details?id=com.smx.app) & the [App Store](https://apps.apple.com/us/app/smx-drives/id6759551598).
- **Kody Technolabs** (2023 to 2025): TakeProfit, a subscription crypto-analytics app, and the Xandria audiobook MVP, both built in teams of four. I also made the Flutter apps for two commercial robots. One of them, [Odigo](https://kodyrobots.com/), went from GITEX 2024 to LuLu Mall, DLF Mall & Jio World Drive.

### Payments

A lot of what I've built has money going through it. RevenueCat subscriptions at 5–6% conversion, Windows in-app purchases built from scratch, the RevenueCat web-purchase experiment, server-verified Razorpay payments in [QuickServe](https://github.com/uveshm003/quickserve) & TakeProfit's subscriptions.

## 🛠️ Side projects

### [Anchor](https://github.com/uveshm003/anchor-android)

<a href="https://github.com/uveshm003/anchor-android/releases"><img alt="Latest pre-release" src="https://img.shields.io/github/v/release/uveshm003/anchor-android?include_prereleases&label=pre-release&color=0E7C6B&style=flat-square" /></a>
<a href="https://github.com/uveshm003/anchor-android/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/uveshm003/anchor-android/ci.yml?branch=main&label=CI&style=flat-square" /></a>

A focus app you can't cheat on from the couch. You start a focus mode by tapping your phone on an NFC sticker or a QR code, and the only way out is to get up and tap it again.

Latest release: <!-- auto:anchor-release -->[v0.2.0](https://github.com/uveshm003/anchor-android/releases/tag/v0.2.0) (pre-release)<!-- /auto:anchor-release -->. It's Kotlin & Jetpack Compose across <!-- auto:anchor-modules -->28<!-- /auto:anchor-modules --> Gradle modules, with <!-- auto:anchor-tests -->280+<!-- /auto:anchor-tests --> tests (Roborazzi screenshot tests included). It doesn't have the INTERNET permission at all, and [a build check](https://github.com/uveshm003/anchor-android/blob/main/build-logic/convention/src/main/kotlin/io/github/uveshm003/anchor/buildlogic/NoInternetPermission.kt) fails CI if any dependency tries to add it. I wrote [the brief](https://github.com/uveshm003/anchor-android/blob/main/docs/PROJECT_BRIEF.md) before any code, and <!-- auto:anchor-adrs -->[12 decision records](https://github.com/uveshm003/anchor-android/tree/main/docs/adr)<!-- /auto:anchor-adrs --> cover the big calls.

### Smaller things

- [AI Dev Toolkit](https://github.com/uveshm003/ai-dev-toolkit) <img src="https://img.shields.io/github/stars/uveshm003/ai-dev-toolkit?style=flat-square&color=C98A12&label=%E2%98%85" alt="GitHub stars" />: my ranked list of skills, plugins & MCP servers for AI coding agents, with install commands.
- [QuickServe](https://github.com/uveshm003/quickserve): a home-services marketplace. Flutter app, Spring Boot API, queue-based order dispatch & server-verified payments.
- [Mosaic](https://github.com/uveshm003/mosaic): the CMS-driven platform behind [my portfolio](https://uveshm003.github.io/). Runs accessibility & performance checks before every deploy.
- [Encore](https://github.com/uveshm003/encore): an offline audio studio. It strips the vocals on-device so you can sing over the track.
- Also [Cairn](https://github.com/uveshm003/cairn), [Clearing](https://github.com/uveshm003/clearing), [SpeakUp](https://github.com/uveshm003/speakup) & [DevAccess](https://github.com/uveshm003/devaccess).

## 🤝 Open source

<a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Amerged%20-user%3Auveshm003&label=merged&color=0E7C6B&labelColor=0B1F2A&style=flat-square" alt="Merged upstream, live count" /></a>
<a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Aopen+-user%3Auveshm003&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Aopen%20-user%3Auveshm003&label=in%20review&color=8E3B8A&labelColor=0B1F2A&style=flat-square" alt="In review upstream, live count" /></a>

I fix bugs in the Dart, Flutter & Kotlin libraries I use, plus a few I just like. I keep it simple: pick a confirmed issue, reproduce it on main, fix one thing, add a test. Only merged PRs are listed here.

<!-- auto:oss-chart -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/oss-dark.svg" />
  <img src="assets/oss-light.svg" alt="Merged upstream PRs by language: Dart and Flutter 38, Kotlin and Android 9, Go 2, Swift 1. 50 in total." />
</picture>
<!-- /auto:oss-chart -->

| Project | What I fixed |
| --- | --- |
| [GRDB.swift](https://github.com/groue/GRDB.swift) <sub>8k+ ★</sub> | [Ignore interruptions when entering read-only mode](https://github.com/groue/GRDB.swift/pull/1900), [shipped in v7.12.1](https://github.com/groue/GRDB.swift/pull/1900#issuecomment-7275277934) |
| [dart_style](https://github.com/dart-lang/dart_style) <sub>the Dart formatter</sub> | [Don't crash on a doc comment in a for-loop header](https://github.com/dart-lang/dart_style/pull/1926) |
| [OpenTelemetry Kotlin](https://github.com/open-telemetry/opentelemetry-kotlin) | [Fall back to the default config when a configurator throws](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1661), plus [two](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1698) [more](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1699) |
| [Riverpod](https://github.com/rrousselGit/riverpod) | [Allow build 5 in riverpod_generator](https://github.com/rrousselGit/riverpod/pull/4945) · [Make the AsyncValueIsLoadingException constructor public](https://github.com/rrousselGit/riverpod/pull/4944) |
| [Serverpod](https://github.com/serverpod/serverpod) | [Skip error reporting on an already closed method-stream websocket](https://github.com/serverpod/serverpod/pull/5905) |
| [Bloc](https://github.com/felangel/bloc) | [bloc_lint: don't split digits in `prefer_file_naming_conventions`](https://github.com/felangel/bloc/pull/4910) |
| [Dart Frog](https://github.com/dart-frog-dev/dart_frog) | [Restore the terminal before closing stdin in `dart_frog dev`](https://github.com/dart-frog-dev/dart_frog/pull/2006) |
| [AntennaPod](https://github.com/AntennaPod/AntennaPod) | [Mark skipped episodes as played again](https://github.com/AntennaPod/AntennaPod/pull/8950) |
| [BitChord](https://github.com/kushagrasinghx/BitChord) <sub>8k+ ★</sub> | 4 player and lyrics fixes, like [the outside shuffle buttons](https://github.com/kushagrasinghx/BitChord/pull/1554) |

<details>
<summary>All merged PRs, by project</summary>

<!-- auto:merged-list -->

- **[agntcy/dir](https://github.com/agntcy/dir)** · [Warn when runtime.adapter.type is ignored](https://github.com/agntcy/dir/pull/2534) · [Name the server address in connection errors](https://github.com/agntcy/dir/pull/2535)
- **[alessonqueirozdev-hub/flutter_notemus](https://github.com/alessonqueirozdev-hub/flutter_notemus)** · [Read and write the common/cut time symbol](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/66) · [Read isFreeTime and additiveGroups from JSON](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/67) · [Warn on the last four silent MusicXML cases](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/70)
- **[AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod)** · [Mark skipped episodes as played again](https://github.com/AntennaPod/AntennaPod/pull/8950)
- **[dart-frog-dev/dart_frog](https://github.com/dart-frog-dev/dart_frog)** · [Restore the terminal before closing stdin in dev](https://github.com/dart-frog-dev/dart_frog/pull/2006)
- **[dart-lang/core](https://github.com/dart-lang/core)** · [Allow dots in option names](https://github.com/dart-lang/core/pull/1080)
- **[dart-lang/dart_style](https://github.com/dart-lang/dart_style)** · [Don't crash on a doc comment in a for loop header](https://github.com/dart-lang/dart_style/pull/1926)
- **[dart-lang/dartdoc](https://github.com/dart-lang/dartdoc)** · [Print help and version from the standalone dartdoc executable](https://github.com/dart-lang/dartdoc/pull/4336) · [Don't treat static methods as overrides](https://github.com/dart-lang/dartdoc/pull/4350)
- **[dart-lang/ecosystem](https://github.com/dart-lang/ecosystem)** · [Accept empty check lists in bin/health.dart](https://github.com/dart-lang/ecosystem/pull/486)
- **[dart-lang/shelf](https://github.com/dart-lang/shelf)** · [shelf_static: ignore invalid If-Modified-Since headers](https://github.com/dart-lang/shelf/pull/557)
- **[dart-lang/test](https://github.com/dart-lang/test)** · [Parse upper-case units in Timeout.parse](https://github.com/dart-lang/test/pull/2817)
- **[dart-lang/tools](https://github.com/dart-lang/tools)** · [Fix :empty and :blank matching the wrong elements](https://github.com/dart-lang/tools/pull/2734) · [Print `||` in `UnionSelector.toString()`](https://github.com/dart-lang/tools/pull/2735) · [Don't use runtimeType in toString](https://github.com/dart-lang/tools/pull/2961)
- **[felangel/bloc](https://github.com/felangel/bloc)** · [Don't split digits in `prefer_file_naming_conventions`](https://github.com/felangel/bloc/pull/4910)
- **[googleapis/google-cloud-dart](https://github.com/googleapis/google-cloud-dart)** · [Reject cyclic maps and lists in WktValue.fromJson](https://github.com/googleapis/google-cloud-dart/pull/412)
- **[groue/GRDB.swift](https://github.com/groue/GRDB.swift)** · [Ignore interruptions when entering the read-only mode](https://github.com/groue/GRDB.swift/pull/1900)
- **[jonasbark/flutter_in_app_update](https://github.com/jonasbark/flutter_in_app_update)** · [Remove the package attribute from the Android manifest](https://github.com/jonasbark/flutter_in_app_update/pull/143)
- **[juliansteenbakker/mobile_scanner](https://github.com/juliansteenbakker/mobile_scanner)** · [Opt in to experimental CameraX APIs so lintDebug passes](https://github.com/juliansteenbakker/mobile_scanner/pull/1852) · [Cancel a pending start on stop and clear the camera on release](https://github.com/juliansteenbakker/mobile_scanner/pull/1886)
- **[kevmoo/analytica.dart](https://github.com/kevmoo/analytica.dart)** · [Ignore directives mentioned in doc comments in CommentDirectiveParser](https://github.com/kevmoo/analytica.dart/pull/205)
- **[Kotlin/dokka](https://github.com/Kotlin/dokka)** · [Keep the CommentTable style on the table, not on its cells](https://github.com/Kotlin/dokka/pull/4637)
- **[kushagrasinghx/BitChord](https://github.com/kushagrasinghx/BitChord)** · [Treat KuGou's "纯音乐，请欣赏" notice as no lyrics](https://github.com/kushagrasinghx/BitChord/pull/898) · [Point the swipe hint the way the swipe skips](https://github.com/kushagrasinghx/BitChord/pull/905) · [Setting to hide the output / Listen Together pill](https://github.com/kushagrasinghx/BitChord/pull/906) · [Outside shuffle buttons use the app's shuffle, not ExoPlayer's](https://github.com/kushagrasinghx/BitChord/pull/1554)
- **[leancodepl/marionette_mcp](https://github.com/leancodepl/marionette_mcp)** · [Time out connect when the VM service stops answering](https://github.com/leancodepl/marionette_mcp/pull/143)
- **[leancodepl/patrol](https://github.com/leancodepl/patrol)** · [Document the --ios option for iOS Simulator runs](https://github.com/leancodepl/patrol/pull/3327) · [Resolve dependencies in gen_from_schema](https://github.com/leancodepl/patrol/pull/3330)
- **[open-telemetry/opentelemetry-kotlin](https://github.com/open-telemetry/opentelemetry-kotlin)** · [Use the default config when a tracer or logger configurator throws](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1661) · [Report the first baggage entry dropped by the 180-entry limit](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1698) · [Return false from Scope.detach() when it is out of order](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1699)
- **[powersync-ja/powersync.dart](https://github.com/powersync-ja/powersync.dart)** · [Reconnect when the sync stream stops receiving data](https://github.com/powersync-ja/powersync.dart/pull/523)
- **[rrousselGit/freezed](https://github.com/rrousselGit/freezed)** · [Enable freezed_lint in the Freezed example](https://github.com/rrousselGit/freezed/pull/1383)
- **[rrousselGit/riverpod](https://github.com/rrousselGit/riverpod)** · [Make the AsyncValueIsLoadingException constructor public](https://github.com/rrousselGit/riverpod/pull/4944) · [Allow build 5 in riverpod_generator](https://github.com/rrousselGit/riverpod/pull/4945)
- **[schultek/jaspr](https://github.com/schultek/jaspr)** · [Render an infinite animation count as `infinite`](https://github.com/schultek/jaspr/pull/1020) · [Let renderComponent run outside its package](https://github.com/schultek/jaspr/pull/1050) · [Export NotificationListener from package:jaspr](https://github.com/schultek/jaspr/pull/1051)
- **[serverpod/serverpod](https://github.com/serverpod/serverpod)** · [Skip error reporting when sending on an already closed method stream websocket](https://github.com/serverpod/serverpod/pull/5905)
- **[simolus3/drift](https://github.com/simolus3/drift)** · [Remove comma after moved insert mode argument](https://github.com/simolus3/drift/pull/3890)
- **[SirusCodes/Heartry](https://github.com/SirusCodes/Heartry)** · [Keep changelog dialog buttons visible on narrow screens](https://github.com/SirusCodes/Heartry/pull/18) · [Wait for shared images to be written before sharing](https://github.com/SirusCodes/Heartry/pull/19)
- **[VeryGoodOpenSource/very_good_cli](https://github.com/VeryGoodOpenSource/very_good_cli)** · [Make the TestEvent extension unnamed](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1872) · [Cover the FileSystemException branch of _expandMembers on every platform](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1873) · [Make the workspace-not-found tests independent of the machine](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1874)
- **[VeryGoodOpenSource/very_good_test_runner](https://github.com/VeryGoodOpenSource/very_good_test_runner)** · [Parse test events split across stdout chunks](https://github.com/VeryGoodOpenSource/very_good_test_runner/pull/66)

<!-- /auto:merged-list -->

</details>

### Nice things maintainers have said

> Thanks for tracking this down and putting together a clean fix with solid regression tests!
>
> <sub>kevmoo · [analytica.dart#205](https://github.com/kevmoo/analytica.dart/pull/205#pullrequestreview-6045811975)</sub>

> Nice fix, thanks for the thorough testing notes. […] The interceptor approach is a much nicer call than touching ~115 wrap sites…
>
> <sub>tkircsi · [agntcy/dir#2535](https://github.com/agntcy/dir/pull/2535#pullrequestreview-6023082578)</sub>

> This is a careful first PR. It closes #64 as specified, and goes a bit further…
>
> <sub>alessonqueirozdev-hub · [flutter_notemus#66](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/66#pullrequestreview-6021086566)</sub>

> That's perfect 👍 Thank you very much!
>
> <sub>groue · [GRDB.swift#1900](https://github.com/groue/GRDB.swift/pull/1900#issuecomment-7273436736)</sub>

> Very nice, thank you!
>
> <sub>munificent · [dart_style#1926](https://github.com/dart-lang/dart_style/pull/1926#pullrequestreview-6121303129)</sub>


## 🧰 Stack

- **Flutter:** Dart, BLoC, Riverpod, Freezed, Drift, ObjectBox, Melos, platform channels
- **Android:** Kotlin, Jetpack Compose, Hilt, Room, WorkManager, coroutines & Flow, NFC, AccessibilityService
- **Payments:** RevenueCat, Razorpay, Windows in-app purchases
- **Testing & shipping:** Patrol, Robolectric, Turbine, Roborazzi, detekt, Azure DevOps, GitHub Actions
- **Also used:** Swift, Spring Boot, Next.js, Postgres, Redis, BLE

## 🌱 Right now

- 🎯 Looking for a product or feature ownership role in Flutter or native Android.
- 🔬 Reading Flutter's framework code for fun, and I have a few PRs open in flutter/flutter.
- ⚓ Adding automatic modes to Anchor, so focus can start on a schedule, on a Wi-Fi network or when a Bluetooth device connects.
- 🔧 Keeping a few dozen open PRs moving upstream.
- 🤖 Building small tools around Claude Code. I use it every day.
- ✍️ Writing about Flutter, how I build software & sometimes philosophy.
- 🗾 Learning Japanese & French, slowly.
- 🧩 Writing poems with banned words & solving Dart puzzles using only method chains.

## 📫 Say hi

If you're hiring for a mobile role where one person owns the feature, I'd love to hear about it. I also take the odd freelance project. And I'm always up for a chat about offline-first apps, subscriptions or building with AI.

[Email](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshm003.github.io/)

<sub>The PR counts, charts & Anchor numbers update themselves every morning. Last change on <!-- auto:date -->16 Dec 2026<!-- /auto:date -->.</sub>
