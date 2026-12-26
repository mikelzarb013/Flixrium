// FLIXRIUM TypeScript type definitions

export interface User {
  id: number
  email: string
  username: string
  full_name?: string
  is_active: boolean
  is_verified: boolean
  avatar_url?: string
  created_at: string
}

export interface Profile {
  id: number
  user_id: number
  name: string
  avatar_color: string
  is_kids_profile: boolean
  is_default: boolean
  created_at: string
}

export interface UserSettings {
  id: number
  user_id: number
  theme: string
  language: string
  auto_play_next: boolean
  skip_intro: boolean
  playback_quality: string
  subtitle_language: string
  audio_language: string
  notifications_enabled: boolean
  download_location: string
  max_concurrent_downloads: number
  created_at: string
  updated_at?: string
}

export interface Genre {
  id: number
  name: string
  slug: string
}

export interface Movie {
  id: number
  title: string
  original_title?: string
  tagline?: string
  overview?: string
  release_date?: string
  runtime?: number
  vote_average?: number
  vote_count: number
  popularity?: number
  poster_path?: string
  backdrop_path?: string
  imdb_id?: string
  tmdb_id?: number
  adult: boolean
  is_demo: boolean
  created_at: string
  updated_at?: string
  genres: Genre[]
  torrent_info?: {
    magnet_uri?: string
    quality_options?: string[]
  }
}

export interface TVShow {
  id: number
  title: string
  original_title?: string
  tagline?: string
  overview?: string
  first_air_date?: string
  last_air_date?: string
  number_of_seasons: number
  number_of_episodes: number
  episode_runtime?: string
  vote_average?: number
  vote_count: number
  popularity?: number
  poster_path?: string
  backdrop_path?: string
  imdb_id?: string
  tmdb_id?: number
  adult: boolean
  is_demo: boolean
  created_at: string
  updated_at?: string
  genres: Genre[]
  torrent_info?: {
    magnet_uri?: string
    quality_options?: string[]
  }
}

export interface TVSeason {
  id: number
  tv_show_id: number
  season_number: number
  title?: string
  overview?: string
  air_date?: string
  poster_path?: string
  episode_count: number
  is_demo: boolean
}

export interface TVEpisode {
  id: number
  season_id: number
  episode_number: number
  title: string
  overview?: string
  air_date?: string
  runtime?: number
  vote_average?: number
  still_path?: string
  is_demo: boolean
}

export interface Collection {
  id: number
  title: string
  description?: string
  poster_path?: string
  backdrop_path?: string
  is_demo: boolean
  created_at: string
}

export interface SearchResult {
  movies: Movie[]
  tv_shows: TVShow[]
  collections: Collection[]
}

export interface Download {
  id: number
  user_id: number
  profile_id?: number
  movie_id?: number
  tv_show_id?: number
  title: string
  media_type: string
  quality: string
  status: string
  progress: number
  size_bytes?: number
  downloaded_bytes: number
  download_url?: string
  save_path?: string
  error_message?: string
  started_at?: string
  completed_at?: string
  created_at: string
  updated_at?: string
}

export interface Activity {
  id: number
  user_id?: number
  profile_id?: number
  action: string
  entity_type: string
  entity_id?: number
  description?: string
  created_at: string
}

export interface WatchProgress {
  id: number
  user_id: number
  profile_id?: number
  movie_id?: number
  tv_show_id?: number
  season_id?: number
  episode_id?: number
  position_seconds: number
  duration_seconds: number
  completed: boolean
  last_watched: string
}

export interface WatchlistItem {
  id: number
  user_id: number
  profile_id?: number
  movie_id?: number
  tv_show_id?: number
  added_at: string
}

export interface Token {
  access_token: string
  token_type: string
}

export interface LoginRequest {
  username: string
  password: string
}

export interface UserCreate {
  email: string
  username: string
  full_name?: string
  password: string
}