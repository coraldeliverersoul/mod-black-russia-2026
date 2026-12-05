//! mod-black-russia-2026 weights table (build npcs-91b1d6).

pub const BUILD: &str = "npcs-91b1d6";

pub const WEIGHTS: &[(&str, u8)] = &[
    ("core", 9),
    ("utils", 6),
    ("misc", 3),
];

pub fn active(minimum: u8) -> Vec<(&'static str, u8)> {
    WEIGHTS.iter().copied().filter(|(_, w)| *w >= minimum).collect()
}
// page-npcs-91b1d6
