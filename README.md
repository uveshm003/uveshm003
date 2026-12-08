<!--
  Uvesh Menpur · GitHub profile README (github.com/uveshm003/uveshm003)

  RULE: every claim is a number or a link. If it can't be checked (closed-source work), say so.
  VOICE: first person, plain, a little playful. No emoji on headings (only in "Right now"),
         no bold slogans at the start of bullets, no em dashes.
  Positioning (job search, from Nov 2026): Flutter and native Android engineer who owns features.
  The hardware work stays, but it's never the headline.

  MAINTENANCE
    - The two PR badges count themselves (shields.io issue search).
    - "35+" and "20+" and the "All merged PRs" list don't. Regenerate the list from:
        gh search prs --author uveshm003 --merged --limit 300 --json url,title,repository -- -user:uveshm003
    - Anchor numbers (modules, tests, decision records) come from its repo.
    - Update "Numbers last checked" at the bottom when you change a number.
    - When the job search ends, remove the "Currently looking for" line, the first "Right now" item
      and the first sentence of "Say hi".
    - The previous README is kept in archive/.
-->

# Hi, I'm Uvesh 👋

I build Flutter and native Android apps, and I like owning a feature the whole way: working out what to build, building it, shipping it, then checking the numbers to see if it actually worked.

By day I'm the primary developer of SyncIT at Halma India, a cross-platform Flutter app I took from proof of concept to production. Before that I shipped 12+ subscription apps across five platforms. In my own time I build Android apps in Kotlin and Compose, and fix bugs in the open-source libraries I use.

**Currently looking for** a product or feature ownership role on a mobile team (Flutter, native Android, or both). Bengaluru, Hyderabad, Pune, Mumbai, Ahmedabad or remote.

[Email](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshm003.github.io/)

## By the numbers

| | |
| --- | --- |
| **35+** | PRs merged into 20+ open-source projects, including GRDB.swift, dart_style, Riverpod and OpenTelemetry Kotlin. [Every one is public.](https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests) |
| **5 → 1** | Older apps at Sensit retired and replaced by SyncIT. |
| **12+** | Subscription apps shipped at Kaymatech, averaging 4,000 to 5,000 installs each. |
| **5–6%** | Premium conversion across those apps. |
| **~99%** | Less manual production work, thanks to a settings tool I pitched and built. |
| **30–35%** | Faster SyncIT after a pass on its database schema and queries. |

The work numbers come from closed-source projects, so you'll have to take my word for them, or ask me about them.

## Work

### SyncIT at Halma India (Sensit Technologies)

*2025 to now · Flutter on Android, iOS and Windows · primary developer in a 25–30 person team across India, the USA and Italy*

[SyncIT](https://sensit-tech.com/gas-leak-detection-software/) connects Sensit's gas-detection instruments to the people who rely on them: utilities, firefighters and hazmat teams. I've worked on it since it was a proof of concept.

- Took it to production and folded 5 older apps into it, as two tiers (Lite and Plus) built from one Melos monorepo.
- Built the offline-first data layer: an ObjectBox store with two-way cloud sync that catches up when the connection comes back, because field sites rarely have good signal.
- Made the app 30–35% faster by reworking the schema and queries, then built the heavy screens on top: live charts, Gantt timelines and reports.
- Noticed production was setting 50 instrument settings by hand, pitched a tool to do it, and built it with the firmware team. Manual effort dropped by about 99%.
- Run the releases for all three platforms through Azure DevOps, and plan the team's work in Wrike with our project and engineering managers.
- Brought AI tooling into the team: a custom LLM agent harness, n8n automations, and the BMAD and GSD workflows. I also help juniors find their way around the codebase.

### Kaymatech

*2025 · Flutter on Android, iOS, macOS, Windows and Linux*

I shipped 12+ subscription apps across all five platforms, averaging 4,000 to 5,000 installs each with a 5–6% premium conversion rate. The company had no in-app purchase setup for Windows, so I designed one and then built the whole Windows lineup. When RevenueCat added web purchases, I ran the experiment on two of our products.

### Before that

- **SMX Drives** (freelance, 2026): a rider app for an EV motor controller, with live telemetry, ride modes, diagnostics and over-the-air firmware updates. I built it and shipped it to [Google Play](https://play.google.com/store/apps/details?id=com.smx.app) and the [App Store](https://apps.apple.com/us/app/smx-drives/id6759551598).
- **Kody Technolabs** (2023 to 2025): TakeProfit, a subscription crypto-analytics app, and the Xandria audiobook MVP, each built in a team of four. Also the Flutter apps for two commercial robots, including [Odigo](https://kodyrobots.com/), which went from GITEX 2024 to LuLu Mall, DLF Mall and Jio World Drive.

### Payments, for the fintech folks

Money has moved through a fair bit of what I've built: RevenueCat subscriptions at 5–6% conversion, Windows in-app purchases built from scratch, a web-purchase experiment, server-verified Razorpay payments in [QuickServe](https://github.com/uveshm003/quickserve), and TakeProfit, a subscription product.

## Things I build on my own

### [Anchor](https://github.com/uveshm003/anchor-android)

<a href="https://github.com/uveshm003/anchor-android/releases"><img alt="Latest pre-release" src="https://img.shields.io/github/v/release/uveshm003/anchor-android?include_prereleases&label=pre-release&color=0E7C6B&style=flat-square" /></a>
<a href="https://github.com/uveshm003/anchor-android/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/uveshm003/anchor-android/ci.yml?branch=main&label=CI&style=flat-square" /></a>

A focus app you can't cheat on from the couch. You start a focus mode by tapping your phone on an NFC sticker or a QR code, and the only way out is to get up and tap it again.

[v0.2.0](https://github.com/uveshm003/anchor-android/releases) is out as a pre-release. Under the hood it's Kotlin and Jetpack Compose across 27 Gradle modules, with 240+ tests, including Roborazzi screenshot tests. It has no INTERNET permission at all, and [a build check](https://github.com/uveshm003/anchor-android/blob/main/build-logic/convention/src/main/kotlin/io/github/uveshm003/anchor/buildlogic/NoInternetPermission.kt) fails CI if a dependency ever sneaks one in. I wrote [the brief](https://github.com/uveshm003/anchor-android/blob/main/docs/PROJECT_BRIEF.md) before the code, and [11 decision records](https://github.com/uveshm003/anchor-android/tree/main/docs/adr) explain the big calls.

### [Unreel](https://github.com/uveshm003/unreel-android)

Block the feed, not the app. Unreel stops Instagram Reels and YouTube Shorts while DMs, search and normal videos keep working. It's early days: the brief and roadmap are public, and the first features are in review.

### Smaller things

- [AI Dev Toolkit](https://github.com/uveshm003/ai-dev-toolkit) <img src="https://img.shields.io/github/stars/uveshm003/ai-dev-toolkit?style=flat-square&color=C98A12&label=%E2%98%85" alt="GitHub stars" />: my ranked list of skills, plugins and MCP servers for AI coding agents, with install commands.
- [QuickServe](https://github.com/uveshm003/quickserve): a home-services marketplace. Flutter app, Spring Boot API, queue-based order dispatch and server-verified payments.
- [Mosaic](https://github.com/uveshm003/mosaic): the CMS-driven platform behind [my portfolio](https://uveshm003.github.io/), with accessibility and performance checks before every deploy.
- [Encore](https://github.com/uveshm003/encore): an offline audio studio that strips the vocals on-device so you can sing over the track.
- Also [Cairn](https://github.com/uveshm003/cairn), [Clearing](https://github.com/uveshm003/clearing), [SpeakUp](https://github.com/uveshm003/speakup) and [DevAccess](https://github.com/uveshm003/devaccess).

## Open source

<a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Amerged+-user%3Auveshm003&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Amerged%20-user%3Auveshm003&label=merged&color=0E7C6B&labelColor=0B1F2A&style=flat-square" alt="Merged upstream, live count" /></a>
<a href="https://github.com/search?q=author%3Auveshm003+is%3Apr+is%3Aopen+-user%3Auveshm003&type=pullrequests"><img src="https://img.shields.io/github/issues-search?query=author%3Auveshm003%20is%3Apr%20is%3Aopen%20-user%3Auveshm003&label=in%20review&color=8E3B8A&labelColor=0B1F2A&style=flat-square" alt="In review upstream, live count" /></a>

I fix bugs in the Dart, Flutter and Kotlin libraries I use, and sometimes in ones I just like. The routine is always the same: find a confirmed issue, reproduce it on main, fix one thing, add a test. Only merged PRs count here.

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

## Stack

- **Flutter:** Dart, BLoC, Riverpod, Freezed, Drift, ObjectBox, Melos, platform channels
- **Android:** Kotlin, Jetpack Compose, Hilt, Room, WorkManager, coroutines and Flow, NFC, AccessibilityService
- **Payments:** RevenueCat, Razorpay, Windows in-app purchases
- **Testing and shipping:** Patrol, Robolectric, Turbine, Roborazzi, detekt, Azure DevOps, GitHub Actions
- **And some:** Swift, Spring Boot, Next.js, Postgres, Redis, BLE

## Right now

- 🎯 Looking for a product or feature ownership role in Flutter or native Android.
- 🔬 Reading Flutter's framework code for fun, and I have a few PRs open in flutter/flutter.
- ⚓ Adding automatic modes to Anchor, so focus can start on a schedule, on a Wi-Fi network or when a Bluetooth device connects.
- 🎞️ Teaching Unreel to tell a Reel from a DM.
- 🔧 Keeping a few dozen open PRs moving upstream.
- 🤖 Building small tools around Claude Code, which I use every day.
- ✍️ Writing about Flutter, how I build software, and now and then philosophy.
- 🗾 Learning Japanese and French, slowly.
- 🧩 Writing poems with banned words, and solving Dart puzzles using only method chains. Constraints are fun.

## Say hi

If you're hiring for a mobile role where one person gets to own the feature, I'd like to hear about it. I also take the odd freelance project, and I'm always happy to talk about offline-first apps, subscriptions or building with AI.

[Email](mailto:uveshmenpur.03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/muhammaduvesh/) · [Portfolio](https://uveshm003.github.io/)

<sub>Numbers last checked on 8 Dec 2026.</sub>
