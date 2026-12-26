"""Database initialization with demo data."""

import asyncio
from datetime import datetime, timedelta

from sqlalchemy import select

from app.core.config import settings
from app.db.database import async_session_maker, engine
from app.models.download import Activity, Download, WatchProgress
from app.models.media import (
    Collection,
    CollectionItem,
    Genre,
    Movie,
    MovieGenre,
    TVEpisode,
    TVSeason,
    TVShow,
    TVShowGenre,
)
from app.models.user import Profile, User, UserSettings
from app.db.database import Base


DEMO_MOVIES = [
    {
        "title": "The Midnight Garden",
        "original_title": "The Midnight Garden",
        "tagline": "Some secrets bloom only at night.",
        "overview": "A cinematic journey through a hidden garden that holds the key to a forgotten past. When a reclusive botanist discovers a mysterious garden that only appears at midnight, she uncovers secrets that will change everything.",
        "release_date": datetime(2024, 3, 15),
        "runtime": 128,
        "vote_average": 8.4,
        "vote_count": 1247,
        "popularity": 95.6,
        "poster_path": "/demo/posters/midnight-garden.jpg",
        "backdrop_path": "/demo/backdrops/midnight-garden.jpg",
        "imdb_id": "tt1234567",
        "tmdb_id": 1001,
        "genres": ["Drama", "Mystery"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_midnight_garden_2024&dn=The.Midnight.Garden.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
    },
    {
        "title": "Neon Horizon",
        "original_title": "Neon Horizon",
        "tagline": "The future is bright. And dangerous.",
        "overview": "In a city where neon lights never fade, a data courier stumbles upon a conspiracy that threatens to reshape society. With time running out, she must deliver the truth before it's erased forever.",
        "release_date": datetime(2024, 6, 22),
        "runtime": 142,
        "vote_average": 7.9,
        "vote_count": 3102,
        "popularity": 112.3,
        "poster_path": "/demo/posters/neon-horizon.jpg",
        "backdrop_path": "/demo/backdrops/neon-horizon.jpg",
        "imdb_id": "tt2345678",
        "tmdb_id": 1002,
        "genres": ["Sci-Fi", "Action", "Thriller"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_neon_horizon_2024&dn=Neon.Horizon.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
    },
    {
        "title": "Crimson Tide",
        "original_title": "Crimson Tide",
        "tagline": "Beneath the surface, nothing is as it seems.",
        "overview": "A naval commander faces a mutiny when conflicting orders arrive during a crisis at sea. As tensions rise aboard the submarine, the line between duty and morality blurs.",
        "release_date": datetime(2023, 11, 8),
        "runtime": 135,
        "vote_average": 8.1,
        "vote_count": 2843,
        "popularity": 88.9,
        "poster_path": "/demo/posters/crimson-tide.jpg",
        "backdrop_path": "/demo/backdrops/crimson-tide.jpg",
        "imdb_id": "tt3456789",
        "tmdb_id": 1003,
        "genres": ["Action", "Drama", "War"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_crimson_tide_2023&dn=Crimson.Tide.2023.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
    },
    {
        "title": "Silent Echo",
        "original_title": "Silent Echo",
        "tagline": "Some memories never fade.",
        "overview": "A composer loses her hearing but discovers she can still create music through vibrations and memory. A poignant story about art, loss, and rediscovery.",
        "release_date": datetime(2024, 1, 12),
        "runtime": 118,
        "vote_average": 8.7,
        "vote_count": 1987,
        "popularity": 103.4,
        "poster_path": "/demo/posters/silent-echo.jpg",
        "backdrop_path": "/demo/backdrops/silent-echo.jpg",
        "imdb_id": "tt4567890",
        "tmdb_id": 1004,
        "genres": ["Drama", "Music"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_silent_echo_2024&dn=Silent.Echo.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
    },
    {
        "title": "Wild Frontier",
        "original_title": "Wild Frontier",
        "tagline": "The west was never won. It was survived.",
        "overview": "A former lawman returns to the town he left behind, only to find it under the grip of a ruthless outlaw gang. Justice demands he pick up his guns one last time.",
        "release_date": datetime(2023, 9, 30),
        "runtime": 151,
        "vote_average": 7.6,
        "vote_count": 1523,
        "popularity": 74.2,
        "poster_path": "/demo/posters/wild-frontier.jpg",
        "backdrop_path": "/demo/backdrops/wild-frontier.jpg",
        "imdb_id": "tt5678901",
        "tmdb_id": 1005,
        "genres": ["Western", "Action"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_wild_frontier_2023&dn=Wild.Frontier.2023.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
    },
    {
        "title": "Midnight Run",
        "original_title": "Midnight Run",
        "tagline": "One night. One city. No rules.",
        "overview": "A bounty hunter and his target form an unlikely alliance as they race through the streets of Los Angeles, pursued by criminals and cops alike.",
        "release_date": datetime(2024, 5, 3),
        "runtime": 124,
        "vote_average": 8.2,
        "vote_count": 2341,
        "popularity": 91.7,
        "poster_path": "/demo/posters/midnight-run.jpg",
        "backdrop_path": "/demo/backdrops/midnight-run.jpg",
        "imdb_id": "tt6789012",
        "tmdb_id": 1006,
        "genres": ["Action", "Comedy", "Thriller"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_midnight_run_2024&dn=Midnight.Run.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
    },
    {
        "title": "Starlight Serenade",
        "original_title": "Starlight Serenade",
        "tagline": "Love among the stars.",
        "overview": "Two astronomers at a remote observatory discover a celestial phenomenon that could change humanity's understanding of the universe — and bring them together.",
        "release_date": datetime(2024, 2, 14),
        "runtime": 132,
        "vote_average": 7.8,
        "vote_count": 1456,
        "popularity": 68.9,
        "poster_path": "/demo/posters/starlight-serenade.jpg",
        "backdrop_path": "/demo/backdrops/starlight-serenade.jpg",
        "imdb_id": "tt7890123",
        "tmdb_id": 1007,
        "genres": ["Romance", "Sci-Fi", "Drama"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_starlight_serenade_2024&dn=Starlight.Serenade.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
    },
    {
        "title": "Iron Protocol",
        "original_title": "Iron Protocol",
        "tagline": "The system is never wrong. Until it is.",
        "overview": "An AI designed to prevent crime begins predicting murders before they happen — including its own creator's death.",
        "release_date": datetime(2024, 8, 19),
        "runtime": 139,
        "vote_average": 8.5,
        "vote_count": 4102,
        "popularity": 134.2,
        "poster_path": "/demo/posters/iron-protocol.jpg",
        "backdrop_path": "/demo/backdrops/iron-protocol.jpg",
        "imdb_id": "tt8901234",
        "tmdb_id": 1008,
        "genres": ["Sci-Fi", "Thriller", "Mystery"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_iron_protocol_2024&dn=Iron.Protocol.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
    },
    {
        "title": "The Last Light",
        "original_title": "The Last Light",
        "tagline": "When darkness falls, hope remains.",
        "overview": "In a post-apocalyptic world where the sun never rises, a small group of survivors searches for the last source of natural light.",
        "release_date": datetime(2023, 12, 25),
        "runtime": 147,
        "vote_average": 8.0,
        "vote_count": 2876,
        "popularity": 97.5,
        "poster_path": "/demo/posters/last-light.jpg",
        "backdrop_path": "/demo/backdrops/last-light.jpg",
        "imdb_id": "tt9012345",
        "tmdb_id": 1009,
        "genres": ["Drama", "Sci-Fi", "Adventure"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_last_light_2023&dn=The.Last.Light.2023.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
    },
    {
        "title": "Golden Hour",
        "original_title": "Golden Hour",
        "tagline": "One hour changes everything.",
        "overview": "A photojournalist trapped in a war zone has just one hour to capture the truth before the final evacuation.",
        "release_date": datetime(2024, 4, 10),
        "runtime": 116,
        "vote_average": 7.7,
        "vote_count": 1923,
        "popularity": 85.3,
        "poster_path": "/demo/posters/golden-hour.jpg",
        "backdrop_path": "/demo/backdrops/golden-hour.jpg",
        "imdb_id": "tt0123456",
        "tmdb_id": 1010,
        "genres": ["Drama", "War", "Thriller"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_golden_hour_2024&dn=Golden.Hour.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
    },
    {
        "title": "Echo Chamber",
        "original_title": "Echo Chamber",
        "tagline": "What you hear isn't always true.",
        "overview": "A podcast host investigates a conspiracy theory and discovers the truth is more terrifying than fiction.",
        "release_date": datetime(2024, 7, 5),
        "runtime": 121,
        "vote_average": 7.4,
        "vote_count": 1654,
        "popularity": 72.1,
        "poster_path": "/demo/posters/echo-chamber.jpg",
        "backdrop_path": "/demo/backdrops/echo-chamber.jpg",
        "imdb_id": "tt1234567",
        "tmdb_id": 1011,
        "genres": ["Mystery", "Thriller", "Drama"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_echo_chamber_2024&dn=Echo.Chamber.2024.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
    },
]


DEMO_TV_SHOWS = [
    {
        "title": "Stellar Command",
        "original_title": "Stellar Command",
        "tagline": "Beyond the stars lies duty.",
        "overview": "Follow the crew of the deep-space vessel Elysium as they explore uncharted systems, encounter alien civilizations, and defend humanity from threats beyond the rim.",
        "first_air_date": datetime(2023, 10, 5),
        "last_air_date": datetime(2024, 3, 18),
        "number_of_seasons": 2,
        "number_of_episodes": 18,
        "episode_runtime": "45",
        "vote_average": 8.5,
        "vote_count": 5642,
        "popularity": 124.8,
        "poster_path": "/demo/posters/stellar-command.jpg",
        "backdrop_path": "/demo/backdrops/stellar-command.jpg",
        "imdb_id": "tt6789012",
        "tmdb_id": 2001,
        "genres": ["Sci-Fi", "Drama", "Adventure"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_stellar_command_s1&dn=Stellar.Command.S01.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
        "seasons": [
            {
                "season_number": 1,
                "title": "First Contact",
                "overview": "The Elysium embarks on its maiden voyage, making first contact with an unknown civilization.",
                "air_date": datetime(2023, 10, 5),
                "poster_path": "/demo/posters/stellar-command-s1.jpg",
                "episode_count": 10,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Launch",
                        "overview": "The crew assembles and the Elysium departs Earth orbit.",
                        "air_date": datetime(2023, 10, 5),
                        "runtime": 45,
                        "vote_average": 8.3,
                        "still_path": "/demo/stills/stellar-command-s1e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "The Anomaly",
                        "overview": "A strange energy signature appears on long-range sensors.",
                        "air_date": datetime(2023, 10, 12),
                        "runtime": 44,
                        "vote_average": 8.1,
                        "still_path": "/demo/stills/stellar-command-s1e2.jpg",
                    },
                    {
                        "episode_number": 3,
                        "title": "First Contact",
                        "overview": "The crew makes contact with an alien vessel near Jupiter.",
                        "air_date": datetime(2023, 10, 19),
                        "runtime": 46,
                        "vote_average": 8.7,
                        "still_path": "/demo/stills/stellar-command-s1e3.jpg",
                    },
                    {
                        "episode_number": 4,
                        "title": "Distress Signal",
                        "overview": "A garbled distress call leads the Elysium into uncharted territory.",
                        "air_date": datetime(2023, 10, 26),
                        "runtime": 43,
                        "vote_average": 8.2,
                        "still_path": "/demo/stills/stellar-command-s1e4.jpg",
                    },
                    {
                        "episode_number": 5,
                        "title": "The Rim",
                        "overview": "At the edge of known space, the crew discovers something impossible.",
                        "air_date": datetime(2023, 11, 2),
                        "runtime": 47,
                        "vote_average": 8.8,
                        "still_path": "/demo/stills/stellar-command-s1e5.jpg",
                    },
                ],
            },
            {
                "season_number": 2,
                "title": "The Rim",
                "overview": "Venturing to the edge of known space, the crew faces their greatest challenge yet.",
                "air_date": datetime(2024, 1, 15),
                "poster_path": "/demo/posters/stellar-command-s2.jpg",
                "episode_count": 8,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Edge of Darkness",
                        "overview": "The crew reaches the edge of mapped space.",
                        "air_date": datetime(2024, 1, 15),
                        "runtime": 46,
                        "vote_average": 8.4,
                        "still_path": "/demo/stills/stellar-command-s2e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "Beyond the Rim",
                        "overview": "What lies beyond the edge of the galaxy?",
                        "air_date": datetime(2024, 1, 22),
                        "runtime": 44,
                        "vote_average": 8.6,
                        "still_path": "/demo/stills/stellar-command-s2e2.jpg",
                    },
                ],
            },
        ],
    },
    {
        "title": "The Agency",
        "original_title": "The Agency",
        "tagline": "Trust no one. Not even yourself.",
        "overview": "Deep within a covert intelligence division, agents operate in the shadows to protect national security. When one agent discovers a mole within the agency, loyalties are tested and lives are at stake.",
        "first_air_date": datetime(2024, 2, 14),
        "last_air_date": datetime(2024, 5, 9),
        "number_of_seasons": 1,
        "number_of_episodes": 10,
        "episode_runtime": "52",
        "vote_average": 8.3,
        "vote_count": 4231,
        "popularity": 115.6,
        "poster_path": "/demo/posters/the-agency.jpg",
        "backdrop_path": "/demo/backdrops/the-agency.jpg",
        "imdb_id": "tt7890123",
        "tmdb_id": 2002,
        "genres": ["Drama", "Thriller"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_the_agency_s1&dn=The.Agency.S01.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
        "seasons": [
            {
                "season_number": 1,
                "title": "Shadow Games",
                "overview": "A new agent joins the division and uncovers a conspiracy at the highest levels.",
                "air_date": datetime(2024, 2, 14),
                "poster_path": "/demo/posters/the-agency-s1.jpg",
                "episode_count": 10,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Infiltration",
                        "overview": "Agent Reynolds goes undercover to expose a mole.",
                        "air_date": datetime(2024, 2, 14),
                        "runtime": 52,
                        "vote_average": 8.1,
                        "still_path": "/demo/stills/the-agency-s1e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "Double Cross",
                        "overview": "Nothing is as it seems when loyalties shift.",
                        "air_date": datetime(2024, 2, 21),
                        "runtime": 51,
                        "vote_average": 8.4,
                        "still_path": "/demo/stills/the-agency-s1e2.jpg",
                    },
                    {
                        "episode_number": 3,
                        "title": "The Mole",
                        "overview": "The identity of the traitor is finally revealed.",
                        "air_date": datetime(2024, 2, 28),
                        "runtime": 53,
                        "vote_average": 8.9,
                        "still_path": "/demo/stills/the-agency-s1e3.jpg",
                    },
                ],
            },
        ],
    },
    {
        "title": "Coastal Lives",
        "original_title": "Coastal Lives",
        "tagline": "Everyone has secrets.",
        "overview": "In a picturesque coastal town where everyone knows everyone's business, the arrival of a stranger exposes long-buried secrets and threatens to tear the community apart.",
        "first_air_date": datetime(2023, 4, 20),
        "last_air_date": datetime(2024, 6, 30),
        "number_of_seasons": 3,
        "number_of_episodes": 24,
        "episode_runtime": "48",
        "vote_average": 7.9,
        "vote_count": 2654,
        "popularity": 91.3,
        "poster_path": "/demo/posters/coastal-lives.jpg",
        "backdrop_path": "/demo/backdrops/coastal-lives.jpg",
        "imdb_id": "tt8901234",
        "tmdb_id": 2003,
        "genres": ["Drama", "Romance"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_coastal_lives_s1&dn=Coastal.Lives.S01.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p"],
        },
        "seasons": [
            {
                "season_number": 1,
                "title": "New Beginnings",
                "overview": "Newcomers arrive in the coastal town, disrupting long-standing relationships.",
                "air_date": datetime(2023, 4, 20),
                "poster_path": "/demo/posters/coastal-lives-s1.jpg",
                "episode_count": 8,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Arrival",
                        "overview": "A mysterious stranger arrives in town.",
                        "air_date": datetime(2023, 4, 20),
                        "runtime": 48,
                        "vote_average": 7.8,
                        "still_path": "/demo/stills/coastal-lives-s1e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "Secrets",
                        "overview": "The town's darkest secrets begin to surface.",
                        "air_date": datetime(2023, 4, 27),
                        "runtime": 47,
                        "vote_average": 7.9,
                        "still_path": "/demo/stills/coastal-lives-s1e2.jpg",
                    },
                    {
                        "episode_number": 3,
                        "title": "Confrontation",
                        "overview": "Residents confront the newcomer about their past.",
                        "air_date": datetime(2023, 5, 4),
                        "runtime": 49,
                        "vote_average": 8.1,
                        "still_path": "/demo/stills/coastal-lives-s1e3.jpg",
                    },
                ],
            },
        ],
    },
    {
        "title": "Neon Nights",
        "original_title": "Neon Nights",
        "tagline": "The city never sleeps. Neither do they.",
        "overview": "In a near-future megacity where corporations rule, a group of hackers fights back against the system one system at a time.",
        "first_air_date": datetime(2024, 1, 10),
        "last_air_date": datetime(2024, 4, 4),
        "number_of_seasons": 1,
        "number_of_episodes": 12,
        "episode_runtime": "42",
        "vote_average": 8.1,
        "vote_count": 3876,
        "popularity": 108.4,
        "poster_path": "/demo/posters/neon-nights.jpg",
        "backdrop_path": "/demo/backdrops/neon-nights.jpg",
        "imdb_id": "tt9012345",
        "tmdb_id": 2004,
        "genres": ["Sci-Fi", "Action", "Cyberpunk"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_neon_nights_s1&dn=Neon.Nights.S01.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
        "seasons": [
            {
                "season_number": 1,
                "title": "System Breach",
                "overview": "The hacker collective known as Ghost makes their first major strike against OmniCorp.",
                "air_date": datetime(2024, 1, 10),
                "poster_path": "/demo/posters/neon-nights-s1.jpg",
                "episode_count": 12,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "Login",
                        "overview": "Ghost member Zero gains access to OmniCorp's mainframe.",
                        "air_date": datetime(2024, 1, 10),
                        "runtime": 42,
                        "vote_average": 8.0,
                        "still_path": "/demo/stills/neon-nights-s1e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "Firewall",
                        "overview": "OmniCorp's security team closes in on the hackers.",
                        "air_date": datetime(2024, 1, 17),
                        "runtime": 41,
                        "vote_average": 7.9,
                        "still_path": "/demo/stills/neon-nights-s1e2.jpg",
                    },
                ],
            },
        ],
    },
    {
        "title": "The Last Kingdom",
        "original_title": "The Last Kingdom",
        "tagline": "One throne. Many claimants. Blood will be spilled.",
        "overview": "In a fractured medieval realm, noble houses vie for the crown while ancient threats stir beyond the border.",
        "first_air_date": datetime(2023, 9, 5),
        "last_air_date": datetime(2024, 2, 28),
        "number_of_seasons": 2,
        "number_of_episodes": 16,
        "episode_runtime": "55",
        "vote_average": 8.6,
        "vote_count": 5123,
        "popularity": 132.7,
        "poster_path": "/demo/posters/last-kingdom.jpg",
        "backdrop_path": "/demo/backdrops/last-kingdom.jpg",
        "imdb_id": "tt0123456",
        "tmdb_id": 2005,
        "genres": ["Drama", "Action", "Historical"],
        "torrent_info": {
            "magnet_uri": "magnet:?xt=urn:btih:demo_last_kingdom_s1&dn=The.Last.Kingdom.S01.1080p.WEBRip.x264-FLIXRIUM&tr=http%3A%2F%2Fdemo.tracker.example.com%3A8080%2Fannounce",
            "quality_options": ["720p", "1080p", "4K"],
        },
        "seasons": [
            {
                "season_number": 1,
                "title": "The Claim",
                "overview": "After the king's death, his heirs begin to maneuver for power.",
                "air_date": datetime(2023, 9, 5),
                "poster_path": "/demo/posters/last-kingdom-s1.jpg",
                "episode_count": 8,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "The Crown",
                        "overview": "The king is dead. Long live the king — but which one?",
                        "air_date": datetime(2023, 9, 5),
                        "runtime": 55,
                        "vote_average": 8.5,
                        "still_path": "/demo/stills/last-kingdom-s1e1.jpg",
                    },
                    {
                        "episode_number": 2,
                        "title": "Blood Oath",
                        "overview": "Noble houses swear allegiance — or prepare for war.",
                        "air_date": datetime(2023, 9, 12),
                        "runtime": 54,
                        "vote_average": 8.4,
                        "still_path": "/demo/stills/last-kingdom-s1e2.jpg",
                    },
                ],
            },
            {
                "season_number": 2,
                "title": "War of Crowns",
                "overview": "The realm descends into civil war as claimants battle for the throne.",
                "air_date": datetime(2024, 1, 10),
                "poster_path": "/demo/posters/last-kingdom-s2.jpg",
                "episode_count": 8,
                "episodes": [
                    {
                        "episode_number": 1,
                        "title": "First Blood",
                        "overview": "The first battle of the war claims many lives.",
                        "air_date": datetime(2024, 1, 10),
                        "runtime": 56,
                        "vote_average": 8.7,
                        "still_path": "/demo/stills/last-kingdom-s2e1.jpg",
                    },
                ],
            },
        ],
    },
]


DEMO_GENRES = [
    "Action", "Adventure", "Animation", "Comedy", "Crime", "Cyberpunk", "Documentary",
    "Drama", "Family", "Fantasy", "Historical", "History", "Horror", "Music", "Mystery",
    "Romance", "Sci-Fi", "Thriller", "War", "Western",
]


DEMO_COLLECTIONS = [
    {
        "title": "Sci-Fi Essentials",
        "description": "Journey to the stars with the best science fiction cinema.",
        "poster_path": "/demo/collections/sci-fi-essentials.jpg",
        "movies": ["Neon Horizon", "Silent Echo"],
    },
    {
        "title": "Drama Collection",
        "description": "Powerful stories that move and inspire.",
        "poster_path": "/demo/collections/drama-collection.jpg",
        "movies": ["The Midnight Garden", "Crimson Tide"],
    },
]


DEMO_USER = {
    "email": "demo@flixrium.app",
    "username": "demo",
    "full_name": "Demo User",
    "password": "demo1234",
}


async def init_demo_data() -> None:
    """Initialize the database with demo data."""
    if not settings.DEMO_DATA_ENABLED:
        return

    async with async_session_maker() as session:
        # Check if data already exists
        result = await session.execute(select(User).limit(1))
        if result.scalar_one_or_none():
            return  # Data already seeded

        # Create demo user
        from app.core.security import get_password_hash

        user = User(
            email=DEMO_USER["email"],
            username=DEMO_USER["username"],
            full_name=DEMO_USER["full_name"],
            hashed_password=get_password_hash(DEMO_USER["password"]),
            is_active=True,
            is_verified=True,
        )
        session.add(user)
        await session.flush()

        # Create default profile
        profile = Profile(
            user_id=user.id,
            name="Demo",
            avatar_color="#007AFF",
            is_default=True,
        )
        session.add(profile)
        await session.flush()

        # Create user settings
        settings_obj = UserSettings(
            user_id=user.id,
            theme="dark",
            language="en",
            auto_play_next=True,
            playback_quality="auto",
            max_concurrent_downloads=3,
        )
        session.add(settings_obj)

        # Create genres
        genre_objs = {}
        for genre_name in DEMO_GENRES:
            genre = Genre(name=genre_name, slug=genre_name.lower().replace(" ", "-"))
            session.add(genre)
            await session.flush()
            genre_objs[genre_name] = genre

        # Create movies
        movie_objs = {}
        for movie_data in DEMO_MOVIES:
            movie_genres = movie_data.pop("genres")
            movie = Movie(**movie_data, is_demo=True)
            session.add(movie)
            await session.flush()
            movie_objs[movie_data["title"]] = movie

            for genre_name in movie_genres:
                mg = MovieGenre(movie_id=movie.id, genre_id=genre_objs[genre_name].id)
                session.add(mg)

        # Create TV shows
        tv_show_objs = {}
        for show_data in DEMO_TV_SHOWS:
            show_genres = show_data.pop("genres")
            seasons_data = show_data.pop("seasons")
            show = TVShow(**show_data, is_demo=True)
            session.add(show)
            await session.flush()
            tv_show_objs[show_data["title"]] = show

            for genre_name in show_genres:
                tsg = TVShowGenre(tv_show_id=show.id, genre_id=genre_objs[genre_name].id)
                session.add(tsg)

            for season_data in seasons_data:
                episodes_data = season_data.pop("episodes")
                season = TVSeason(
                    tv_show_id=show.id,
                    is_demo=True,
                    **season_data,
                )
                session.add(season)
                await session.flush()

                for ep_data in episodes_data:
                    episode = TVEpisode(
                        season_id=season.id,
                        is_demo=True,
                        **ep_data,
                    )
                    session.add(episode)

        # Create collections
        for collection_data in DEMO_COLLECTIONS:
            collection_movies = collection_data.pop("movies")
            collection = Collection(**collection_data, is_demo=True)
            session.add(collection)
            await session.flush()

            for movie_title in collection_movies:
                movie = movie_objs[movie_title]
                ci = CollectionItem(
                    collection_id=collection.id,
                    movie_id=movie.id,
                    item_type="movie",
                )
                session.add(ci)

        # Create some watch progress
        midnight_garden = movie_objs["The Midnight Garden"]
        watch = WatchProgress(
            user_id=user.id,
            profile_id=profile.id,
            movie_id=midnight_garden.id,
            position_seconds=1245,
            duration_seconds=7680,
            completed=False,
            last_watched=datetime.utcnow() - timedelta(days=2),
        )
        session.add(watch)

        # Create some downloads
        neon_horizon = movie_objs["Neon Horizon"]
        download = Download(
            user_id=user.id,
            profile_id=profile.id,
            movie_id=neon_horizon.id,
            title="Neon Horizon",
            media_type="movie",
            quality="1080p",
            status="completed",
            progress=100.0,
            size_bytes=4500000000,
            downloaded_bytes=4500000000,
            save_path="/downloads/Neon.Horizon.2024.1080p.mkv",
            completed_at=datetime.utcnow() - timedelta(days=1),
        )
        session.add(download)

        # Create activity
        activity = Activity(
            user_id=user.id,
            profile_id=profile.id,
            action="watch",
            entity_type="movie",
            entity_id=midnight_garden.id,
            description="Watched The Midnight Garden",
            activity_metadata=None,
        )
        session.add(activity)

        await session.commit()
        print("Demo data initialized successfully!")


async def init_db() -> None:
    """Initialize database and tables."""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    await init_demo_data()


if __name__ == "__main__":
    asyncio.run(init_db())