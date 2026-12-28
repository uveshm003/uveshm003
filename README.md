<!-- How the numbers update, and what to edit by hand: see MAINTAINING.md -->

# Hi, I'm Uvesh 👋

I build mobile apps in Flutter & native Android. 3+ years of Flutter at work, shipping to Android, iOS & desktop. Kotlin & Jetpack Compose in my own apps and in fixes to the libraries I use. I like owning a feature end to end, from working out what to build to checking that it actually worked after release.

Right now I'm the main app developer on SyncIT at Halma India, which I took from a proof of concept to production. I also know how to get the best out of AI tools, and I set them up for my whole team.

**Open to** SDE-2 roles in Flutter or native Android. Bengaluru, Hyderabad, Pune, Mumbai, Ahmedabad or remote.

[Email](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshmenpur-flutter.vercel.app/)

## 📊 By the numbers

<!-- auto:numbers-chart -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/numbers-dark.svg" />
  <img src="assets/numbers-light.svg" alt="5 older apps replaced by SyncIT at Halma India. SyncIT 30 to 35% faster after a query and loading rework. 12+ subscription apps shipped at Kaymatech on five platforms, with 5 to 6% of users going premium. 6 apps brought to Windows with in-app purchases I built. 63 PRs merged upstream across 35 projects." />
</picture>
<!-- /auto:numbers-chart -->

<sub>The work numbers come from closed-source apps, so there are no links for those, but I'm happy to walk you through any of them. The open-source PRs are [all public](https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003+-org%3Alumaviz&type=pullrequests).</sub>

## 💼 Work

### SyncIT at Halma India (Sensit Technologies)

*2025 to now · Flutter on Android, iOS & Windows*

[SyncIT](https://sensit-tech.com/gas-leak-detection-software/) connects Sensit's gas-detection instruments to the utilities, firefighters & hazmat teams who use them. I'm the main app developer, working with a 25–30 person team across firmware, hardware, QA & product in India, the USA & Italy. I've been on it since it was a proof of concept.

- Took it to production, where it replaced 5 older apps. Two tiers (Lite & Plus), both built from one Melos monorepo.
- Built the offline-first data layer. Data lives in ObjectBox on the device and syncs both ways with the cloud once the connection is back, since field sites rarely have good signal.
- When I picked it up, the queries were slow, controllers loaded things no screen needed yet & navigation felt sluggish with no transitions. I rewrote the queries, cut the extra loading & added proper animations. Measured in the profiler & DevTools, the app got 30–35% faster.
- Built the heavy screens too, like live charts, Gantt timelines & reports.
- Changing an instrument's configuration used to mean clicking through menus on the instrument itself. I proposed an app that connects a phone or laptop to it and sends the settings as commands, then built it with the firmware team.
- I ship releases on all three platforms through Azure DevOps, and plan the work in Wrike with our project & engineering managers.
- Set up how the team works with AI: a custom LLM agent harness, n8n automations for the repetitive work, and the BMAD & GSD workflows for planning & building with agents. I also help juniors find their way around the codebase.

### Kaymatech

*2025 · 9 months · Flutter on Android, iOS, macOS, Windows & Linux*

Kaymatech runs its own portfolio of subscription apps, and I built whichever app was trending at the time. That came to 12+ apps across five platforms, each with roughly 4,000 to 5,000 installs, and around 5–6% of users went premium.

Flutter's purchase plugins didn't support Windows, so I built in-app purchases there myself through platform channels. That started a new Windows portfolio, and I brought the first 6 of our existing apps to it.

Before I left I tried RevenueCat's new web purchases on two apps. It didn't work out. On the web a user can clear their storage & get a fresh trial, so there was no reliable way to limit trials.

### Kody Technolabs

*2023 to 2025 · Flutter on Android & iOS*

- TakeProfit, a subscription crypto-analytics app, and the Xandria audiobook MVP. Both built in teams of four.
- Worked on the Flutter app for [Odigo](https://kodyrobots.com/), an advertising robot with two mirrored displays. The app talks to the robot through the ROS SDK, platform channels & Socket.IO. Odigo was shown at GITEX 2024 and now runs in LuLu Mall, DLF Mall & Jio World Drive.
- Built the ad panel for Dasher, a delivery robot, with scheduled content & remote file transfer.

### Freelance

SMX Drives (2026). I built & shipped the rider app for their EV motor controller, with live telemetry, ride modes, diagnostics & over-the-air firmware updates. It's on [Google Play](https://play.google.com/store/apps/details?id=com.smx.app) & the [App Store](https://apps.apple.com/us/app/smx-drives/id6759551598).

## 🛠️ Side projects

### [Anchor](https://github.com/uveshm003/anchor-android)

<a href="https://github.com/uveshm003/anchor-android/releases"><img alt="Latest pre-release" src="https://img.shields.io/github/v/release/uveshm003/anchor-android?include_prereleases&label=pre-release&color=0E7C6B&style=flat-square" /></a>
<a href="https://github.com/uveshm003/anchor-android/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/uveshm003/anchor-android/ci.yml?branch=main&label=CI&style=flat-square" /></a>

A focus app you can't cheat on from the couch. You start a focus mode by tapping your phone on an NFC sticker or a QR code, and the only way out is to get up and tap it again.

Latest release: <!-- auto:anchor-release -->[v0.2.0](https://github.com/uveshm003/anchor-android/releases/tag/v0.2.0) (pre-release)<!-- /auto:anchor-release -->. It's Kotlin & Jetpack Compose across <!-- auto:anchor-modules -->28<!-- /auto:anchor-modules --> Gradle modules (features, core & services, plus baseline profiles, benchmarks & custom lint rules), with <!-- auto:anchor-tests -->280+<!-- /auto:anchor-tests --> tests, Roborazzi screenshot tests included. It has no INTERNET permission at all, and [a build check](https://github.com/uveshm003/anchor-android/blob/main/build-logic/convention/src/main/kotlin/io/github/uveshm003/anchor/buildlogic/NoInternetPermission.kt) fails CI if any dependency tries to add it. I wrote [the brief](https://github.com/uveshm003/anchor-android/blob/main/docs/PROJECT_BRIEF.md) before any code, and <!-- auto:anchor-adrs -->[12 decision records](https://github.com/uveshm003/anchor-android/tree/main/docs/adr)<!-- /auto:anchor-adrs --> cover the big calls.

### Smaller things

- [QuickServe](https://github.com/uveshm003/quickserve): a home-services marketplace. Flutter app, Spring Boot API, queue-based order dispatch & server-verified Razorpay payments.
- [SpeakUp](https://github.com/uveshm003/speakup): an offline-first Flutter app for practising spoken English, on Android, iOS & desktop.
- [Mosaic](https://github.com/uveshm003/mosaic): the CMS-driven platform behind [my portfolio](https://uveshmenpur-flutter.vercel.app/). Runs accessibility & performance checks before every deploy.
- [AI Dev Toolkit](https://github.com/uveshm003/ai-dev-toolkit) <img src="https://img.shields.io/github/stars/uveshm003/ai-dev-toolkit?style=flat-square&color=C98A12&label=%E2%98%85" alt="GitHub stars" />: my ranked list of skills, plugins & MCP servers for AI coding agents, with install commands.

## 🤝 Open source

<a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003+-org%3Alumaviz&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Amerged%20-user%3Auveshm003%20-org%3Alumaviz&label=merged&color=0E7C6B&labelColor=0B1F2A&style=flat-square" alt="Merged upstream, live count" /></a>

I fix bugs in the libraries I use, mostly Dart, Flutter & Kotlin. I keep it simple: pick a confirmed issue, reproduce it on main, fix one thing, add a test. Only merged PRs are listed here.

<!-- auto:oss-chart -->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/oss-dark.svg" />
  <img src="assets/oss-light.svg" alt="Merged upstream PRs by language: Dart and Flutter 50, Kotlin and Android 10, Swift 1, Other 2. 63 in total." />
</picture>
<!-- /auto:oss-chart -->

| Project | What I fixed |
| --- | --- |
| [PowerSync](https://github.com/powersync-ja/powersync.dart) <sub>offline sync for Flutter</sub> | [Reconnect when the sync stream stops receiving data](https://github.com/powersync-ja/powersync.dart/pull/523) |
| [flutter_stripe](https://github.com/flutter-stripe/flutter_stripe) <sub>1k+ ★</sub> | [Add `onBehalfOf` to `IntentConfiguration`, which the native side already read but Dart never sent](https://github.com/flutter-stripe/flutter_stripe/pull/2523) |
| [mobile_scanner](https://github.com/juliansteenbakker/mobile_scanner) <sub>1k+ ★</sub> | [Cancel a pending camera start on stop & clear the camera on release (Android)](https://github.com/juliansteenbakker/mobile_scanner/pull/1886) |
| [GRDB.swift](https://github.com/groue/GRDB.swift) <sub>8k+ ★</sub> | [Ignore interruptions when entering read-only mode](https://github.com/groue/GRDB.swift/pull/1900), [shipped in v7.12.1](https://github.com/groue/GRDB.swift/pull/1900#issuecomment-7275277934) |
| [dart_style](https://github.com/dart-lang/dart_style) <sub>the Dart formatter</sub> | [Don't crash on a doc comment in a for-loop header](https://github.com/dart-lang/dart_style/pull/1926) |
| [OpenTelemetry Kotlin](https://github.com/open-telemetry/opentelemetry-kotlin) | [Fall back to the default config when a configurator throws](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1661), plus [two](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1698) [more](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1699) |
| [Serverpod](https://github.com/serverpod/serverpod) <sub>3k+ ★</sub> | [Skip error reporting on an already closed method-stream websocket](https://github.com/serverpod/serverpod/pull/5905) |
| [Obtainium](https://github.com/ImranR98/Obtainium) <sub>22k+ ★</sub> | [Apply the minimum update age to apps that have no release yet](https://github.com/ImranR98/Obtainium/pull/3555) |
| [BitChord](https://github.com/kushagrasinghx/BitChord) <sub>9k+ ★</sub> | 4 player & lyrics PRs, like [the outside shuffle buttons](https://github.com/kushagrasinghx/BitChord/pull/1554) |

<details>
<summary>All merged PRs, by project</summary>

<!-- auto:merged-list -->

- **[agntcy/dir](https://github.com/agntcy/dir)** · [Warn when runtime.adapter.type is ignored](https://github.com/agntcy/dir/pull/2534) · [Name the server address in connection errors](https://github.com/agntcy/dir/pull/2535)
- **[alessonqueirozdev-hub/flutter_notemus](https://github.com/alessonqueirozdev-hub/flutter_notemus)** · [Read and write the common/cut time symbol](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/66) · [Read isFreeTime and additiveGroups from JSON](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/67) · [Warn on the last four silent MusicXML cases](https://github.com/alessonqueirozdev-hub/flutter_notemus/pull/70)
- **[AntennaPod/AntennaPod](https://github.com/AntennaPod/AntennaPod)** · [Mark skipped episodes as played again](https://github.com/AntennaPod/AntennaPod/pull/8950) · [Update widget when the current episode is cleared while paused](https://github.com/AntennaPod/AntennaPod/pull/8997)
- **[cfug/dio](https://github.com/cfug/dio)** · [🐛 Don't report `withCredentials` as a CORS preflight trigger](https://github.com/cfug/dio/pull/2635)
- **[dart-frog-dev/dart_frog](https://github.com/dart-frog-dev/dart_frog)** · [Parse cookies containing separators](https://github.com/dart-frog-dev/dart_frog/pull/1983) · [Restore the terminal before closing stdin in dev](https://github.com/dart-frog-dev/dart_frog/pull/2006)
- **[dart-lang/core](https://github.com/dart-lang/core)** · [Fix RangeError in FixedDateTimeFormatter on short input](https://github.com/dart-lang/core/pull/1041) · [Allow dots in option names](https://github.com/dart-lang/core/pull/1080)
- **[dart-lang/dart_style](https://github.com/dart-lang/dart_style)** · [Don't crash on a doc comment in a for loop header](https://github.com/dart-lang/dart_style/pull/1926)
- **[dart-lang/dartdoc](https://github.com/dart-lang/dartdoc)** · [Print help and version from the standalone dartdoc executable](https://github.com/dart-lang/dartdoc/pull/4336) · [Don't treat static methods as overrides](https://github.com/dart-lang/dartdoc/pull/4350)
- **[dart-lang/ecosystem](https://github.com/dart-lang/ecosystem)** · [Accept empty check lists in bin/health.dart](https://github.com/dart-lang/ecosystem/pull/486)
- **[dart-lang/shelf](https://github.com/dart-lang/shelf)** · [shelf_static: ignore invalid If-Modified-Since headers](https://github.com/dart-lang/shelf/pull/557)
- **[dart-lang/test](https://github.com/dart-lang/test)** · [Parse upper-case units in Timeout.parse](https://github.com/dart-lang/test/pull/2817)
- **[dart-lang/tools](https://github.com/dart-lang/tools)** · [Fix :empty and :blank matching the wrong elements](https://github.com/dart-lang/tools/pull/2734) · [Print `||` in `UnionSelector.toString()`](https://github.com/dart-lang/tools/pull/2735) · [Handle escape sequences split across input chunks](https://github.com/dart-lang/tools/pull/2736) · [Don't use runtimeType in toString](https://github.com/dart-lang/tools/pull/2961)
- **[felangel/bloc](https://github.com/felangel/bloc)** · [Don't split digits in `prefer_file_naming_conventions`](https://github.com/felangel/bloc/pull/4910)
- **[flutter-stripe/flutter_stripe](https://github.com/flutter-stripe/flutter_stripe)** · [Add onBehalfOf to IntentConfiguration](https://github.com/flutter-stripe/flutter_stripe/pull/2523)
- **[googleapis/google-cloud-dart](https://github.com/googleapis/google-cloud-dart)** · [Reject cyclic maps and lists in WktValue.fromJson](https://github.com/googleapis/google-cloud-dart/pull/412) · [Look up the default project ID on first use](https://github.com/googleapis/google-cloud-dart/pull/452)
- **[groue/GRDB.swift](https://github.com/groue/GRDB.swift)** · [Ignore interruptions when entering the read-only mode](https://github.com/groue/GRDB.swift/pull/1900)
- **[ImranR98/Obtainium](https://github.com/ImranR98/Obtainium)** · [Apply the minimum update age to apps that have no release yet](https://github.com/ImranR98/Obtainium/pull/3555)
- **[jonasbark/flutter_in_app_update](https://github.com/jonasbark/flutter_in_app_update)** · [Remove the package attribute from the Android manifest](https://github.com/jonasbark/flutter_in_app_update/pull/143)
- **[juliansteenbakker/mobile_scanner](https://github.com/juliansteenbakker/mobile_scanner)** · [Opt in to experimental CameraX APIs so lintDebug passes](https://github.com/juliansteenbakker/mobile_scanner/pull/1852) · [Cancel a pending start on stop and clear the camera on release](https://github.com/juliansteenbakker/mobile_scanner/pull/1886)
- **[kevmoo/analytica.dart](https://github.com/kevmoo/analytica.dart)** · [Ignore directives mentioned in doc comments in CommentDirectiveParser](https://github.com/kevmoo/analytica.dart/pull/205)
- **[Kotlin/dokka](https://github.com/Kotlin/dokka)** · [Keep the CommentTable style on the table, not on its cells](https://github.com/Kotlin/dokka/pull/4637)
- **[leancodepl/marionette_mcp](https://github.com/leancodepl/marionette_mcp)** · [Time out connect when the VM service stops answering](https://github.com/leancodepl/marionette_mcp/pull/143)
- **[leancodepl/patrol](https://github.com/leancodepl/patrol)** · [Document the --ios option for iOS Simulator runs](https://github.com/leancodepl/patrol/pull/3327) · [Escape test bundle import aliases that clash with Dart names](https://github.com/leancodepl/patrol/pull/3328) · [Resolve dependencies in gen_from_schema](https://github.com/leancodepl/patrol/pull/3330)
- **[open-telemetry/opentelemetry-kotlin](https://github.com/open-telemetry/opentelemetry-kotlin)** · [Use the default config when a tracer or logger configurator throws](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1661) · [Report the first baggage entry dropped by the 180-entry limit](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1698) · [Return false from Scope.detach() when it is out of order](https://github.com/open-telemetry/opentelemetry-kotlin/pull/1699)
- **[powersync-ja/powersync.dart](https://github.com/powersync-ja/powersync.dart)** · [Reconnect when the sync stream stops receiving data](https://github.com/powersync-ja/powersync.dart/pull/523)
- **[rrousselGit/freezed](https://github.com/rrousselGit/freezed)** · [Enable freezed_lint in the Freezed example](https://github.com/rrousselGit/freezed/pull/1383)
- **[rrousselGit/riverpod](https://github.com/rrousselGit/riverpod)** · [Make the AsyncValueIsLoadingException constructor public](https://github.com/rrousselGit/riverpod/pull/4944) · [Allow build 5 in riverpod_generator](https://github.com/rrousselGit/riverpod/pull/4945)
- **[schultek/jaspr](https://github.com/schultek/jaspr)** · [Render an infinite animation count as `infinite`](https://github.com/schultek/jaspr/pull/1020) · [Let renderComponent run outside its package](https://github.com/schultek/jaspr/pull/1050) · [Export NotificationListener from package:jaspr](https://github.com/schultek/jaspr/pull/1051)
- **[serverpod/serverpod](https://github.com/serverpod/serverpod)** · [Skip error reporting when sending on an already closed method stream websocket](https://github.com/serverpod/serverpod/pull/5905) · [Bump `googleapis` to accept `19.x`](https://github.com/serverpod/serverpod/pull/6149)
- **[serverpod/una](https://github.com/serverpod/una)** · [An OTP slot draws the border its decoration gives it](https://github.com/serverpod/una/pull/14)
- **[simolus3/drift](https://github.com/simolus3/drift)** · [Remove comma after moved insert mode argument](https://github.com/simolus3/drift/pull/3890) · [Wait for running transactions before reopening a database](https://github.com/simolus3/drift/pull/3941)
- **[SirusCodes/Heartry](https://github.com/SirusCodes/Heartry)** · [Keep changelog dialog buttons visible on narrow screens](https://github.com/SirusCodes/Heartry/pull/18) · [Wait for shared images to be written before sharing](https://github.com/SirusCodes/Heartry/pull/19)
- **[TeamBitChord/BitChord](https://github.com/TeamBitChord/BitChord)** · [Treat KuGou's "纯音乐，请欣赏" notice as no lyrics](https://github.com/TeamBitChord/BitChord/pull/898) · [Point the swipe hint the way the swipe skips](https://github.com/TeamBitChord/BitChord/pull/905) · [Setting to hide the output / Listen Together pill](https://github.com/TeamBitChord/BitChord/pull/906) · [Outside shuffle buttons use the app's shuffle, not ExoPlayer's](https://github.com/TeamBitChord/BitChord/pull/1554)
- **[VeryGoodOpenSource/very_good_cli](https://github.com/VeryGoodOpenSource/very_good_cli)** · [Make the TestEvent extension unnamed](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1872) · [Cover the FileSystemException branch of _expandMembers on every platform](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1873) · [Make the workspace-not-found tests independent of the machine](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1874) · [Remove the file-wide lint suppressions in usage tests](https://github.com/VeryGoodOpenSource/very_good_cli/pull/1875)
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

## 🧰 Stack

- **Flutter:** Dart, BLoC, Riverpod, Freezed, Drift, ObjectBox, Melos, platform channels
- **Android:** Kotlin, Jetpack Compose, Hilt, Room, WorkManager, coroutines & Flow, NFC, AccessibilityService
- **Payments:** RevenueCat, Razorpay, Windows in-app purchases
- **Testing & shipping:** Patrol, Robolectric, Turbine, Roborazzi, detekt, Azure DevOps, GitHub Actions
- **Also used:** Swift, Spring Boot, Next.js, Postgres, Redis, BLE

## 🌱 Right now

- 🎯 Looking for an SDE-2 role in Flutter or native Android.
- ⚓ Teaching Anchor to block the endless feed without blocking the whole app. YouTube Shorts works on main, Instagram Reels is next.
- 🗾 Learning Japanese & French, slowly.

## 📫 Say hi

If you're hiring for a mobile team where engineers own features end to end, I'd love to hear about it. I also take the odd freelance project. And I'm always up for a chat about offline-first apps, subscriptions or getting the most out of AI tools.

[Email](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshmenpur-flutter.vercel.app/)

<sub>The numbers & PR list update daily. Last change on <!-- auto:date -->28 Dec 2026<!-- /auto:date -->.</sub>
