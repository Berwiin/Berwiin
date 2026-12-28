<div align="center">

# Hi, I'm Martin

**I make apps for iOS, Android, macOS and Windows, and watch faces for Garmin.**<br>
I also like to help other projects and translate them into Czech.

</div>

```rust
use std::fmt;

#[allow(dead_code)]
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
                ("web", vec!["JavaScript", "HTML5", "CSS3", "CesiumJS"]),
                ("wearables", vec!["Monkey C", "Garmin Connect IQ"]),
                ("scripting", vec!["Python", "Shell", "Tampermonkey"]),
                ("hardware", vec!["FPV drones", "Analog cameras", "3D printing"]),
                ("tools", vec!["Git", "GitHub Actions"]),
            ],
            gaming: vec!["GTA 6", "Cyberpunk 2077"],
        }
    }
}

impl fmt::Display for Berwin {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}", self.name)
    }
}

fn main() {
    let me = Berwin::new();
    println!("{me}");
}
```

## Projects

| Project | What it does | Runs on |
| --- | --- | --- |
| [**MLAB**](https://github.com/Berwiin/MLAB) | Dithering, analog film, infrared and film looks for photos and videos | iPhone, Android, macOS, Windows |
| [**Nightwave FM**](https://github.com/Berwiin/nightwave) | Your songs as a radio that never stops, plus an audiobook player | iPhone, Android, macOS, Windows |
| [**MFPV Simulator**](https://github.com/Berwiin/M-FPV-simulator) | FPV drone simulator over a photorealistic 3D Earth | macOS, Windows |
| [**M-POWERPLAY-FX**](https://github.com/Berwiin/M-POWERPLAY-FX) | Live effects, film looks, frames and titles | ImmersionRC PowerPlay |
| [**SLAJD**](https://github.com/Berwiin/SLAJD) | Text on a tram LED panel, and a teleprompter | iPhone, Android, macOS, Windows |
| [**Playlist Sync**](https://github.com/Berwiin/playlist-sync-YT-Spotify) | Keeps Spotify and YouTube Music playlists the same | macOS, Windows |

<div align="center">

**[All my apps in one place](https://github.com/Berwiin/APPS-BY-BERWIN)**

</div>
