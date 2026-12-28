<p align="center"><img src="img/berwiin.webp" width="100%" alt="BERWIIN, a short night drive animation"></p>

<h3 align="center">Hi, I'm Martin. I make apps for phones and computers, and watch faces for Garmin.</h3>

```rust
use std::fmt;

struct Berwin {
    username: &'static str,
    name: &'static str,
    code: Vec<(&'static str, Vec<&'static str>)>,
    gaming: Vec<&'static str>,
}

impl Berwin {
    fn new() -> Self {
        Self {
            username: "Berwiin",
            name: "Martin",
            code: vec![
                ("mobile", vec!["Flutter", "Dart", "Swift"]),
                ("desktop", vec!["Flutter", "SwiftUI", "Python"]),
                ("web", vec!["JavaScript", "PHP", "HTML5", "CSS3"]),
                ("browser", vec!["Tampermonkey", "CesiumJS"]),
                ("embedded", vec!["C", "Monkey C", "Garmin Connect IQ"]),
                ("scripting", vec!["Python", "PowerShell", "Shell"]),
                ("hardware", vec!["FPV", "Analog cameras", "3D printing"]),
                ("design", vec!["Photoshop", "Topaz AI", "Fusion 360"]),
                ("tools", vec!["VS Code", "Git", "GitHub Actions"]),
            ],
            gaming: vec![
                "Escape from Tarkov",
                "Fragmentary Order",
                "Bodycam",
                "GTA IV",
                "GTA VI",
                "Cyberpunk 2077",
            ],
        }
    }
}

impl fmt::Display for Berwin {
    fn fmt(&self, f: &mut fmt::Formatter<'_>) -> fmt::Result {
        writeln!(f, "{} ({})", self.name, self.username)?;

        writeln!(f, "\nCode:")?;
        for (category, items) in &self.code {
            writeln!(f, "  {}: {}", category, items.join(", "))?;
        }

        writeln!(f, "\nGaming:")?;
        for game in &self.gaming {
            writeln!(f, "  - {game}")?;
        }
        Ok(())
    }
}

fn main() {
    let me = Berwin::new();
    println!("{me}");
}
```

## Projects

<p align="center">
<a href="https://github.com/Berwiin/M-POWERPLAY-FX"><img src="img/projects/m-powerplay-fx.webp" width="418" alt="M-POWERPLAY-FX: Live effects, film looks, frames and titles for analog cameras. Runs on ImmersionRC PowerPlay."></a>
<a href="https://github.com/Berwiin/MLAB"><img src="img/projects/mlab.webp" width="418" alt="MLAB: Dithering, analog film, infrared and film looks for photos and videos. Runs on iPhone, Android, macOS, Windows."></a>
<a href="https://github.com/Berwiin/nightwave"><img src="img/projects/nightwave.webp" width="418" alt="Nightwave FM: Your songs as a radio that never stops, plus an audiobook player. Runs on iPhone, Android, macOS, Windows."></a>
<a href="https://github.com/Berwiin/M-FPV-simulator"><img src="img/projects/mfpv-simulator.webp" width="418" alt="MFPV Simulator: FPV drone simulator over a photorealistic 3D Earth. Runs on macOS, Windows."></a>
<a href="https://github.com/Berwiin/Monolit"><img src="img/projects/monolit.webp" width="418" alt="Monolit: Turns one line into a finished prompt for Nano Banana or Midjourney. Runs on iPhone, Android, macOS, Windows."></a>
<a href="https://github.com/Berwiin/Claude-auto-continue"><img src="img/projects/claude-auto-continue.webp" width="418" alt="Claude Auto Continue: Picks your Claude chat up again after the usage limit resets. Runs on Browser with Tampermonkey."></a>
<a href="https://github.com/Berwiin/SLAJD"><img src="img/projects/slajd.webp" width="418" alt="SLAJD: Your text on a tram LED panel, and a teleprompter. Runs on iPhone, Android, macOS, Windows."></a>
<a href="https://github.com/Berwiin/playlist-sync-YT-Spotify"><img src="img/projects/playlist-sync.webp" width="418" alt="Playlist Sync: Keeps Spotify and YouTube Music playlists the same. Runs on macOS, Windows, web."></a>
<a href="https://github.com/Berwiin/ios_dictation_advance"><img src="img/projects/diktuj.webp" width="418" alt="Diktuj: Dictation that puts punctuated text right where you are typing. Runs on iPhone, macOS."></a>
<a href="https://github.com/Berwiin/macos_cleaner"><img src="img/projects/macos-cleaner.webp" width="418" alt="macOS Cleaner: Frees up disk space from caches, logs, builds and old app versions. Runs on macOS."></a>
</p>

<p align="center"><a href="https://github.com/Berwiin/APPS-BY-BERWIN"><img src="img/all-apps.webp" width="260" alt="All my apps in one place"></a></p>

## Languages

<p align="center"><picture>
<source media="(max-width: 600px)" srcset="img/languages-phone.webp">
<img src="img/languages.webp" width="100%" alt="Languages: Dart, Swift, Python, JavaScript, Monkey C, C, Java, PHP, Shell, PowerShell, HTML5, CSS3">
</picture></p>

## Tools

<p align="center"><picture>
<source media="(max-width: 600px)" srcset="img/tools-phone.webp">
<img src="img/tools.webp" width="100%" alt="Tools: Flutter, Connect IQ, Electron, Cesium, Tampermonkey, GitHub Actions, VS Code, Git, Photoshop, Fusion 360, Blender, Topaz AI">
</picture></p>

## Activity

<p align="center"><img src="stats/stats.webp" width="100%" alt="Public GitHub activity: contributions, projects, stars, followers and most used languages"></p>
