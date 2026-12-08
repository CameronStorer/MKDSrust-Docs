"""The mkdsrust.com pages around the documentation: home, download, built-in mods, rules, 404.

Everything is static. Links are root-relative: the site is served from the domain root, the documentation from
/docs/. The mod list comes from Mods/index.json in the MKDSrust repository at build time (the Pages workflow also
rebuilds daily, so new mods show up without a docs commit).
"""
from pathlib import Path
import hashlib
import html
import json
import re
import urllib.request

ROOT = Path(__file__).resolve().parent
REPO_URL = 'https://github.com/CameronStorer/MKDSrust'
RELEASES_URL = f'{REPO_URL}/releases'
WINDOWS_ZIP_URL = f'{REPO_URL}/releases/latest/download/MKDSrust-windows-x64.zip'
LINUX_TAR_URL = f'{REPO_URL}/releases/latest/download/MKDSrust-linux-x64.tar.gz'
ANDROID_WINDOWS_URL = f'{REPO_URL}/releases/latest/download/MKDSrust-android-builder-windows-x64.zip'
ANDROID_LINUX_URL = f'{REPO_URL}/releases/latest/download/MKDSrust-android-builder-linux-x64.tar.gz'
MODS_INDEX_URL = 'https://raw.githubusercontent.com/CameronStorer/MKDSrust/main/Mods/index.json'
SITE_URL = 'https://mkdsrust.com'
ASSETS = ('style.css', 'theme.css', 'pages.css', 'site.js')


def asset_versions():
    return {name: hashlib.sha256((ROOT / 'assets' / name).read_bytes()).hexdigest()[:10] for name in ASSETS}


def head(title, description, path):
    v = asset_versions()
    full = f'{title} · MKDSrust' if title else 'MKDSrust: Mario Kart DS, running natively on PC'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full)}</title><meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{SITE_URL}{path}">
<meta property="og:title" content="{html.escape(full)}"><meta property="og:description" content="{html.escape(description)}">
<meta property="og:type" content="website"><meta property="og:url" content="{SITE_URL}{path}"><meta property="og:image" content="{SITE_URL}/assets/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon.png"><link rel="apple-touch-icon" href="/assets/icon.png">
<script>try{{var m=document.cookie.match(/(?:^|; )theme=(light|dark|system)/),t=m?m[1]:localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script><link rel="stylesheet" href="/assets/fonts.css"><link rel="stylesheet" href="/assets/style.css?v={v['style.css']}"><link rel="stylesheet" href="/assets/theme.css?v={v['theme.css']}"><link rel="stylesheet" href="/assets/pages.css?v={v['pages.css']}"><script src="/assets/site.js?v={v['site.js']}" defer></script></head>'''


NAV = (('/download/', 'Download', 'download'), ('/mods/', 'Mods', 'mods'), ('/docs/', 'Docs', 'docs'))


def header(active, menu_label=None):
    nav = ''.join(f'<a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a>' for href, label, key in NAV)
    nav += f'<a href="{REPO_URL}">GitHub</a>'
    menu = (f'<button id="menu-toggle" aria-controls="sidebar" aria-expanded="false" aria-label="{menu_label}" title="{menu_label}"><svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>'
            if menu_label else '')
    return f'''<body><a class="skip" href="#main">Skip to content</a>
<header><div class="header-inner"><a class="brand" href="/" aria-label="MKDSrust home"><img src="/assets/icon.png" width="30" height="30" alt=""><span class="wordmark">MKDS<span>rust</span></span></a>
<nav aria-label="Primary">{nav}</nav>
<div class="header-actions"><button id="theme-toggle" type="button" aria-label="Colour theme"><span class="tt-icon" aria-hidden="true"></span><span class="tt-label">System</span></button>
<a class="header-download" href="/download/">Download</a></div>{menu}</div></header>'''


def footer():
    return f'''<footer class="site-footer"><div class="speedline" aria-hidden="true"></div><div class="footer-inner"><div><a class="brand" href="/"><img src="/assets/icon.png" width="26" height="26" alt=""><span class="wordmark">MKDS<span>rust</span></span></a><p>A fan-made native PC port of Mario Kart DS, built from your own cartridge.</p></div><div><p class="eyebrow">Project</p><a href="/download/">Download</a><a href="/mods/">Built-in mods</a><a href="{REPO_URL}">Source on GitHub</a><a href="/policy/">Rules and takedowns</a></div><div><p class="eyebrow">Documentation</p><a href="/docs/">Overview</a><a href="/docs/guides--status.html">Project status</a><a href="/docs/guides--faq.html">FAQ</a><a href="/docs/functions.html">Function explorer</a></div></div><div class="footer-notices">Independent research by Cameron Storer.
<br>Not affiliated with or endorsed by Nintendo. No ROMs or extracted game files are hosted here. Mario Kart is a trademark of Nintendo.
<p>Code <a href="{REPO_URL}/blob/main/LICENSE">GPL-3.0</a>, docs <a href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0</a>.</p></div></footer></body></html>'''


def page(title, description, path, active, body):
    """A site page: the shared header, the body and the footer."""
    return head(title, description, path) + header(active) + f'<main id="main" class="site-main">{body}</main>' + footer()


DOWNLOAD_ICON = '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11m0 0-4.5-4.5M12 15l4.5-4.5M5 19h14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'

FACTS = [
    ('Native', 'Mario Kart DS rebuilt as a Windows and Linux program written in Rust. No CPU emulator runs while you play.'),
    ('From your cartridge', 'MKDSrust builds the game on your computer from your own dump, asked for once. Nothing from Nintendo is downloaded or shared.'),
    ('Nothing to set up', 'No Visual Studio, Rust or system packages. The first start builds the game with a precompiled runtime, then opens it.'),
    ('Everything in F10', 'Press F10 in the game for settings, saves, 30 achievements (what your save already earned counts) and the built-in mods: widescreen, split screen, local network and online play. Vanilla by default.'),
    ('Light on your PC', 'Since 2.0.2 the DS work behind each frame takes well under half the time it did in 2.0.0, frame for frame the same game. That matters most for four-player split screen and older machines.'),
    ('Open source', 'Code under GPL-3.0, docs under CC BY-SA 4.0. MKDSrust can write the generated Rust for your copy of the game, with real names.'),
]

STATUS = [
    ('Recompilation', 'Done', 'All 12,736 functions run natively. Accuracy mode matches the DS frame for frame.'),
    ('Decompilation', 'Done', "99.5% of the game's functions are named and typed (wireless and ARM7 code excluded)."),
    ('PC release', 'Released', 'One program for Windows, Linux and the Steam Deck: widescreen, split screen for up to four players (experimental), local network play and online play through WiiLink WFC.'),
    ('Android', 'Experimental', 'Since 2.1.0; its own download since 2.3.1 (Android builder for Windows or Linux): build-android.bat / build-android.sh make the app for your phone from your dump, then install it over USB or Wi-Fi.'),
    ('Speed and readable Rust', 'In progress', "Removing the simulated DS from the game's code step by step: first where it costs speed, then where plain Rust makes modding easier."),
    ('Toolbox', 'Paused', 'A visual editor for characters, karts and tracks. On hold while the above comes first.'),
]

STEPS = [
    ('Download', 'Get MKDSrust and extract it anywhere.'),
    ('Pick your dump', 'Open MKDSrust and choose your Mario Kart DS (USA) dump. It is the only time you are asked.'),
    ('Build, then play', 'The first build takes several minutes, then the game opens. After that it opens straight away.'),
]


def rows(items):
    return ''.join(f'<div class="row"><dt>{html.escape(a)}</dt><dd>{html.escape(b)}</dd></div>' for a, b in items)


STATE_CLASS = {'Done': 'state-done', 'Released': 'state-live', 'In progress': 'state-wip', 'Experimental': 'state-wip'}

# After the download, in order of importance (the "Start here" panel).
MORE = [
    ('02', 'Built-in mods', 'Widescreen, split screen, camera, local network and online play ship inside the game. Switch them on in F10.', '/mods/', 'See the mods'),
    ('03', 'Docs', 'How the port works, project status, the FAQ and the function explorer.', '/docs/', 'Read the docs'),
    ('04', 'GitHub', 'The source, releases and issue tracker. Bug reports and pull requests welcome.', REPO_URL, 'Source on GitHub'),
]


def home():
    e = html.escape
    facts = ''.join(f'<div class="panel fact"><dt><span class="dot{" flag" if i % 2 else ""}" aria-hidden="true"></span>{e(t)}</dt><dd>{e(b)}</dd></div>' for i, (t, b) in enumerate(FACTS))
    status = ''.join(f'<div class="row"><dt>{e(p)} <span class="state {STATE_CLASS.get(st, "")}">{e(st)}</span></dt><dd>{e(b)}</dd></div>' for p, st, b in STATUS)
    steps = ''.join(f'<li><span class="step-number" aria-hidden="true">{i}</span><div><p class="step-title">{e(t)}</p><p class="muted">{e(b)}</p></div></li>' for i, (t, b) in enumerate(STEPS, 1))
    more = ''.join(f'<li><span class="more-n">{n}</span><div><h2>{e(t)}</h2><p class="muted">{e(b)}</p><p><a class="arrow-link" href="{h}">{e(c)} <span aria-hidden="true">&rarr;</span></a></p></div></li>' for n, t, b, h, c in MORE)
    body = f'''<section class="hero"><p class="eyebrow"><span class="dot" aria-hidden="true"></span>Fan-made port · Windows · Linux · Steam Deck</p>
<h1 class="display hero-title">Mario Kart DS, running <span class="flagline">natively</span> on&nbsp;PC.</h1>
<p class="lead">A native port, built on your own computer from your own cartridge dump, in widescreen and with multiplayer and mods built in. Free and open source.</p>
<div class="hero-actions"><a class="button big" href="/download/">{DOWNLOAD_ICON}Download</a></div></section>
<section aria-label="Start here" class="panel start">
<div class="start-main"><p class="more-n">01</p><h2>Download</h2><p class="muted">MKDSrust for Windows 10/11, Linux and the Steam Deck. It asks for your dump once, builds the game and opens it, and keeps it up to date.</p>
<div class="hero-actions"><a class="button big" href="{WINDOWS_ZIP_URL}">{DOWNLOAD_ICON}Windows</a><a class="button big" href="{LINUX_TAR_URL}">{DOWNLOAD_ICON}Linux</a><a class="text-link muted" href="{RELEASES_URL}">Release notes</a></div>
<p class="files">windows-x64.zip · linux-x64.tar.gz · <a href="/download/">requirements</a></p></div>
<ol class="start-more">{more}</ol></section>
<figure class="shot"><img src="/assets/widescreen-race.jpg" width="1280" height="720" alt="Mario Kart DS running natively on PC in 16:9 widescreen: Figure-8 Circuit with the HUD at the edges and the track-only map overlay"><figcaption class="caption">The Widescreen mod's Combined layout, from a build of the author's own cartridge. MKDSrust ships no game data.</figcaption></figure>
<section class="split" id="about"><h2>What it is</h2><dl class="facts">{facts}</dl></section>
<section class="split" id="status"><h2>Where it stands</h2><dl class="rows">{status}</dl></section>
<section class="split" id="how"><h2>How it works</h2><div><ol class="steps">{steps}</ol>
<p class="muted small">You need your own dump of Mario Kart DS, USA version (AMCE). We don't host or link to ROMs. <a href="/download/">Full requirements</a>. Also on <a href="https://recomplauncher.com/game/mkdsrust">RecompLauncher</a>.</p></div></section>'''
    return page('', 'Play Mario Kart DS natively on Windows, Linux and the Steam Deck, built from your own cartridge: widescreen, split screen, local and online play. Free and open source.', '/', '', body)


# On once a release carries build-android.bat / build-android.sh (MKDSrust --android).
ANDROID_READY = True
ANDROID_GUIDE = f'{REPO_URL}/blob/main/docs/ANDROID.md'


def android_dialog():
    """The Android row's popup: build the app on Windows or Linux, with the three steps."""
    return f'''<dialog id="android-dialog" class="android-dialog" aria-labelledby="android-title">
<button class="dialog-close" type="button" aria-label="Close" onclick="this.closest(&quot;dialog&quot;).close()">&times;</button>
<p class="eyebrow">Android (experimental)</p><h2 id="android-title">Build the app on your computer</h2>
<p class="muted">The Android app is made on your Windows or Linux computer from your own dump, then put on your phone. There is no app to download: it holds your copy of the game.</p>
<div class="android-pick"><a class="button big" href="{ANDROID_WINDOWS_URL}">{DOWNLOAD_ICON}Windows</a><a class="button big" href="{ANDROID_LINUX_URL}">{DOWNLOAD_ICON}Linux</a></div>
<ol class="ruled">
<li>Extract the Android builder and open <code>build-android.bat</code> (Windows) or <code>build-android.sh</code> (Linux). The same scripts are in the normal download too.</li>
<li>Give it your dump if MKDSrust doesn't have it yet. The first time it asks you to agree to Google's license and downloads the Android compiler (about 750 MB).</li>
<li>Connect your phone with USB debugging, or scan the QR code on the same Wi-Fi, and install. Android 8.0 or newer, arm64.</li></ol>
<p class="muted small"><a href="{ANDROID_GUIDE}">The full Android guide</a></p></dialog>'''


# Platform marks, drawn simply in the page's colours (currentColor), 24-unit boxes.
LOGOS = {
    'windows': '<path d="M3 5.2 10.4 4.2v7.2H3zM11.4 4 21 2.7v8.7h-9.6zM3 12.5h7.4v7.3L3 18.8zM11.4 12.5H21v8.8L11.4 20z"/>',
    'linux': '<path d="M12 2.5c-2.6 0-4 2.1-4 4.9 0 1.3.3 2.3-.5 3.6-1.3 2-2.9 4.3-2.9 6.6 0 .6.2 1.1.5 1.5-.9.4-1.6.9-1.3 1.6.4.9 2.5.6 4 1 1 .3 2 .3 2.5-.6h3.4c.5.9 1.5.9 2.5.6 1.5-.4 3.6-.1 4-1 .3-.7-.4-1.2-1.3-1.6.3-.4.5-.9.5-1.5 0-2.3-1.6-4.6-2.9-6.6-.8-1.3-.5-2.3-.5-3.6 0-2.8-1.4-4.9-4-4.9z"/><path fill="var(--soft)" d="M12 9.6c-1.9 0-3.4 3-3.4 6.2 0 2.1 1.3 3.4 3.4 3.4s3.4-1.3 3.4-3.4c0-3.2-1.5-6.2-3.4-6.2z"/><circle fill="var(--soft)" cx="10.5" cy="6.6" r="1"/><circle fill="var(--soft)" cx="13.5" cy="6.6" r="1"/><path fill="var(--flag)" d="M10.4 8.3h3.2L12 9.9z"/>',
    'deck': '<circle cx="12" cy="12" r="10"/><path d="M1.6 12.9 8.4 15.7M8.6 15.4 14.6 9.6" fill="none" stroke="var(--paper)" stroke-width="2.3" stroke-linecap="round"/><circle fill="var(--paper)" cx="15.4" cy="9" r="4"/><circle cx="15.4" cy="9" r="3"/><circle fill="var(--paper)" cx="15.4" cy="9" r="2"/><circle fill="var(--paper)" cx="8.6" cy="15.6" r="2.4"/><circle cx="8.6" cy="15.6" r="1.4"/>',
    'android': '<path d="M6.2 9.6a5.8 5.8 0 0 1 11.6 0zM7.4 4.1l1.3 2.2M16.6 4.1l-1.3 2.2" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/><circle fill="var(--soft)" cx="9.4" cy="7.6" r=".8"/><circle fill="var(--soft)" cx="14.6" cy="7.6" r=".8"/><rect x="6.2" y="10.6" width="11.6" height="8" rx="1.6"/><rect x="3.4" y="10.6" width="2" height="6" rx="1"/><rect x="18.6" y="10.6" width="2" height="6" rx="1"/><rect x="8.3" y="17" width="2" height="4.6" rx="1"/><rect x="13.7" y="17" width="2" height="4.6" rx="1"/>',
    'mac': '<path d="M16.4 12.7c0-2.3 1.9-3.4 2-3.5-1.1-1.6-2.8-1.8-3.4-1.8-1.4-.1-2.8.9-3.5.9s-1.9-.8-3.1-.8C6.8 7.5 5 8.9 5 12c0 2 .8 4.2 1.7 5.6.8 1.2 1.6 2.5 2.8 2.4 1.1 0 1.6-.7 2.9-.7s1.7.7 2.9.7c1.2 0 2-1.2 2.7-2.4.9-1.3 1.2-2.5 1.2-2.6 0 0-2.8-1.1-2.8-4.3zM14.2 5.6c.6-.8 1-1.8.9-2.9-.9 0-2 .6-2.7 1.4-.6.7-1.1 1.8-.9 2.8 1 .1 2-.5 2.7-1.3z"/>',
    'source': '<path d="M8.5 7 3.5 12l5 5M15.5 7l5 5-5 5M13.4 4.5l-2.8 15" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
}


def logo(name):
    return f'<span class="platform-logo" aria-hidden="true"><svg viewBox="0 0 24 24" width="30" height="30" fill="currentColor">{LOGOS[name]}</svg></span>'


def download():
    def card(key, name, tag, text, file, action):
        pill = f' <span class="state state-wip">{tag}</span>' if tag else ''
        return f'<li class="platform panel">{logo(key)}<h3>{name}{pill}</h3><p class="muted">{text}</p><p class="mono small muted">{file}</p>{action}</li>'

    cards = [
        card('windows', 'Windows', '', 'Windows 10/11, x64. Extract the zip and open <code>MKDSrust.exe</code>.', 'MKDSrust-windows-x64.zip', f'<a class="button" href="{WINDOWS_ZIP_URL}">{DOWNLOAD_ICON}Download</a>'),
        card('linux', 'Linux', '', 'x86_64, glibc 2.31+ (Ubuntu 20.04+, Debian 11+, Fedora 32+). Extract and run <code>./MKDSrust</code>.', 'MKDSrust-linux-x64.tar.gz', f'<a class="button" href="{LINUX_TAR_URL}">{DOWNLOAD_ICON}Download</a>'),
        card('deck', 'Steam Deck', '', 'The Linux download runs on SteamOS as it is. Set up once in Desktop Mode, then play in Gaming Mode.', 'MKDSrust-linux-x64.tar.gz · <a href="#steam-deck">how</a>', f'<a class="button" href="{LINUX_TAR_URL}">{DOWNLOAD_ICON}Download</a>'),
    ]
    if ANDROID_READY:
        cards.append(card('android', 'Android', 'Experimental', 'Made on your Windows or Linux computer from your own dump, then installed on your phone.', f'build-android.bat · .sh · <a href="{ANDROID_GUIDE}">guide</a>', f'<button class="button" type="button" onclick="document.getElementById(&quot;android-dialog&quot;).showModal()">{DOWNLOAD_ICON}Build for Android</button>'))
    else:
        cards.append(card('android', 'Android', 'Soon', 'Built on your PC from your own dump, then copied to your phone. Not released yet.', '&nbsp;', '<a class="button secondary" href="/docs/guides--status.html">Project status</a>'))
    others = [
        ('mac', 'macOS', 'No download yet: build it from the source (untested).', '#mac', 'Instructions'),
        ('source', 'Source code', 'Code, issues and releases on GitHub. GPL-3.0-or-later.', REPO_URL, 'Open on GitHub'),
    ]
    cards_html = ''.join(cards)
    other = ''.join(f'<li class="other panel">{logo(k)}<div><p class="build-name">{n}</p><p class="muted small">{t}</p></div><a class="arrow-link" href="{u}">{b} &rarr;</a></li>' for k, n, t, u, b in others)
    body = f'''<div class="page-head"><h1 class="display">Download</h1>
<p class="lead">MKDSrust builds the game on your computer from your own Mario Kart DS (USA) dump, then opens it. It contains no Nintendo files.</p></div>
<section aria-labelledby="builds"><h2 id="builds" class="eyebrow">Pick your system</h2><ul class="platforms">{cards_html}</ul>
<p class="muted small release-line">Latest release, notes and checksums: <a href="{RELEASES_URL}">all releases</a>. Not code-signed: if SmartScreen or an antivirus warns, see <a href="{REPO_URL}/blob/main/docs/ANTIVIRUS.md">antivirus warnings</a>.</p></section>{android_dialog() if ANDROID_READY else ''}
<div class="two-col"><section><h2>What you need</h2><ul class="ruled">
<li>Your own dump of Mario Kart DS, USA version (game code AMCE).</li>
<li>An internet connection for the first build. It downloads a precompiled runtime and a private Rust toolchain.</li>
<li>About 5 GB of free disk space and some minutes for the first build (2-3 GB of it is a build cache you can clear later in F10 &gt; System). MKDSrust keeps a copy of your dump to rebuild after updates, so you are never asked again.</li></ul></section>
<section><h2>What we don't do</h2><ul class="ruled">
<li>We don't host, link to or help you find ROMs. Dump your own cartridge.</li>
<li>We don't distribute the built game or extracted files. Don't share yours either. See the <a href="/policy/">rules</a>.</li></ul></section></div>
<section id="steam-deck" class="panel deck"><p class="eyebrow">Steam Deck</p><h2>Play it in Gaming Mode</h2>
<p class="muted">The easiest way is <a href="https://recomplauncher.com/game/mkdsrust">RecompLauncher</a>: it sets MKDSrust up and starts it full screen with your controller. Or set it up yourself, no terminal, packages or developer mode needed:</p>
<ol class="steps">
<li><span class="step-number" aria-hidden="true">1</span><div><p class="step-title">Desktop Mode</p><p class="muted">Download the Linux build and extract it, for example into your home folder.</p></div></li>
<li><span class="step-number" aria-hidden="true">2</span><div><p class="step-title">First start</p><p class="muted">Open <code>MKDSrust</code> and pick your dump. Keep the Deck on power: the first build takes a while on its four cores.</p></div></li>
<li><span class="step-number" aria-hidden="true">3</span><div><p class="step-title">Add to Steam</p><p class="muted">Steam &gt; Games &gt; Add a Non-Steam Game to My Library, choose <code>MKDSrust</code>, then play it from Gaming Mode.</p></div></li>
</ol>
<p class="muted small">On a Deck the game opens with both screens side by side. Press the right stick in for the pause menu and its Settings (the F10 menu): there you switch on <strong>Couch</strong> for split screen on one Deck, or <strong>Local network play</strong> to race other Decks and PCs.</p></section>
<section aria-labelledby="other"><h2 id="other" class="eyebrow">Other ways</h2><ul class="others">{other}</ul></section>
<section id="mac" class="panel deck"><p class="eyebrow">macOS <span class="state state-wip">Untested</span></p><h2>Build it on a Mac</h2>
<p class="muted">There is no Mac download yet, and nobody has reported a Mac build. The source build scripts support macOS, so you can try it in Terminal. Reports, good or bad, are welcome in <a href="{REPO_URL}/issues">issues</a>.</p>
<ol class="steps">
<li><span class="step-number" aria-hidden="true">1</span><div><p class="step-title">Tools</p><p class="muted">Install Apple's command line tools with <code>xcode-select --install</code>, then Rust from <a href="https://rustup.rs">rustup.rs</a>. Reopen Terminal.</p></div></li>
<li><span class="step-number" aria-hidden="true">2</span><div><p class="step-title">Source</p><p class="muted"><code>git clone {REPO_URL}</code>, then <code>cd MKDSrust</code>.</p></div></li>
<li><span class="step-number" aria-hidden="true">3</span><div><p class="step-title">Build and play</p><p class="muted"><code>sh build.sh /path/to/your-dump.nds</code>, then <code>sh play.sh</code>. The first build takes a while; later ones reuse the cache.</p></div></li>
</ol></section>'''
    return page('Download', 'Download MKDSrust for Windows, Linux, the Steam Deck and Android. It builds Mario Kart DS natively from your own cartridge dump.', '/download/', 'download', body)


ID = re.compile(r'^[a-z0-9-]{1,40}$')


def parse_index(data):
    """Well-formed entries only, whose path matches their tier (as the old site checked)."""
    if not isinstance(data, dict) or data.get('format') != 1 or not isinstance(data.get('mods'), list):
        return []
    out = []
    for m in data['mods']:
        if not isinstance(m, dict) or m.get('tier') not in ('official', 'community') or not ID.match(str(m.get('id', ''))):
            continue
        path = f"Mods/{m['id']}" if m['tier'] == 'official' else f"Mods/community/{m['id']}"
        text_ok = all(isinstance(m.get(k), str) and 0 < len(m[k]) <= 300 for k in ('name', 'version', 'license', 'category', 'summary'))
        lists_ok = isinstance(m.get('authors'), list) and m['authors'] and all(isinstance(a, str) for a in m['authors'])
        if m.get('path') != path or not text_ok or not lists_ok or not isinstance(m.get('description'), str) or len(m['description']) > 5000:
            continue
        out.append(m)
    return out


def load_mods():
    try:
        with urllib.request.urlopen(MODS_INDEX_URL, timeout=20) as r:
            return parse_index(json.loads(r.read().decode('utf-8'))), True
    except Exception:
        return [], False


def mods(catalog=None):
    found, ok = catalog if catalog is not None else load_mods()
    cards = []
    for m in found:
        paragraphs = ''.join(f'<p>{html.escape(p)}</p>' for p in m['description'].split('\n\n') if p.strip())
        tier = 'Official' if m['tier'] == 'official' else 'Community'
        cards.append(f'''<article class="mod" id="{m['id']}"><div class="mod-head"><h2>{html.escape(m['name'])}</h2><span class="state">{tier} · {html.escape(m['category'])} · {html.escape(m['version'])}</span></div>
<p class="lead-small">{html.escape(m['summary'])}</p><details><summary>More about it</summary>{paragraphs}</details>
<p class="mono small muted">By {html.escape(', '.join(m['authors']))} · {html.escape(m['license'])} · <a href="{REPO_URL}/tree/main/{m['path']}">source and readme</a></p></article>''')
    if not cards:
        cards.append(f'<p class="notice">The mod list could not be loaded when this page was built. See <a href="{REPO_URL}/tree/main/Mods">the Mods folder on GitHub</a>.</p>' if not ok else '<p class="muted">No mods listed yet.</p>')
    body = f'''<div class="page-head"><h1 class="display">Built-in mods</h1>
<p class="lead">These ship inside MKDSrust. The game starts vanilla, exactly like the DS: switch mods on in the game's <strong>F10</strong> menu (Mods tab), and they apply the next time you start the game. No rebuild.</p></div>
<div class="mods">{''.join(cards)}</div>
<p class="muted small">Mods live in the repository's <a href="{REPO_URL}/tree/main/Mods">Mods folder</a>. Community mods arrive through pull requests: <a href="{REPO_URL}/blob/main/Mods/README.md">how to submit one</a>.</p>'''
    return page('Built-in mods', 'The mods built into MKDSrust: widescreen, split screen, camera, local network play and online play through WiiLink WFC.', '/mods/', 'mods', body)


def policy():
    body = f'''<div class="page-head"><h1 class="display">Rules and takedowns</h1>
<p class="lead">MKDSrust is a fan project. It is not affiliated with or endorsed by Nintendo.</p></div>
<article class="prose">
<h2>Your copy stays yours</h2>
<p>You must own the game and make your own lawful dump. MKDSrust supplies tools and original research metadata, with no Nintendo code, ROM or game assets. Generated source, extracted files and built games are personal-use outputs: do not share them.</p>
<h2>Not allowed here or in the repository</h2>
<ul><li>Game ROMs, save files or files extracted from the game, whole or modified. Mods change game files only through patches applied to each player's own copy.</li>
<li>Links to ROM download sites.</li><li>Other people's work without permission, or anything that tries to harm players.</li></ul>
<h2>Mods</h2>
<p>Built-in mods are reviewed in the <a href="{REPO_URL}/tree/main/Mods">repository</a>; community mods arrive through pull requests and follow the same rules.</p>
<h2>Takedowns and reports</h2>
<p>Rights holders and players can report anything that breaks these rules by <a href="{REPO_URL}/issues/new">opening an issue</a>. Reported material is reviewed and removed if it breaks the rules.</p>
</article>'''
    return page('Rules and takedowns', 'What MKDSrust hosts, what it never hosts, and how to report a problem.', '/policy/', '', body)


def not_found():
    body = '''<div class="page-head"><h1 class="display">Page not found</h1>
<p class="lead">That page does not exist (any more). The documentation moved to <a href="/docs/">/docs/</a>.</p>
<div class="hero-actions"><a class="button" href="/">Home</a><a class="button secondary" href="/docs/">Documentation</a></div></div>'''
    return page('Page not found', 'Page not found.', '/404.html', '', body)


def redirect(target):
    """A small page for an old documentation URL (docs used to live at the root of docs.mkdsrust.com)."""
    t = html.escape(target)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved · MKDSrust</title>
<link rel="canonical" href="{SITE_URL}{t}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={t}">
<script>location.replace("{t}" + location.hash)</script></head><body><p>This page moved to <a href="{t}">{t}</a>.</p></body></html>'''


def write_site(out, doc_pages, catalog=None):
    """Writes the site pages into `out`; `doc_pages` are the documentation file names (for redirects and the sitemap)."""
    for rel, text in (('index.html', home()), ('download/index.html', download()), ('mods/index.html', mods(catalog)),
                      ('policy/index.html', policy()), ('404.html', not_found())):
        p = out / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding='utf-8')
    # old docs.mkdsrust.com/<page>.html links, should that name point at this site
    for name in doc_pages:
        if name != 'index.html':
            (out / name).write_text(redirect(f'/docs/{name}'), encoding='utf-8')
    urls = ['/', '/download/', '/mods/', '/policy/', '/docs/'] + [f'/docs/{n}' for n in sorted(doc_pages) if n != 'index.html']
    (out / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + ''.join(f'  <url><loc>{SITE_URL}{u}</loc></url>\n' for u in urls) + '</urlset>\n', encoding='utf-8')
    (out / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n', encoding='utf-8')
