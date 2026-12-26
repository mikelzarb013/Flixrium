// FLIXRIUM API Client
import axios, { AxiosError, InternalAxiosRequestConfig } from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || '/api'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor to add auth token
api.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    const token = localStorage.getItem('flixrium_token')
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Response interceptor for auth errors
api.interceptors.response.use(
  (response) => response,
  (error: AxiosError) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('flixrium_token')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export default api

// Auth API
export const authAPI = {
  login: (username: string, password: string) =>
    api.post('/v1/auth/login', { username, password }),
  register: (data: {
    email: string
    username: string
    full_name?: string
    password: string
  }) => api.post('/v1/auth/register', data),
  me: () => api.get('/v1/auth/me'),
}

// User API
export const userAPI = {
  getProfiles: () => api.get('/v1/users/me/profiles'),
  createProfile: (data: {
    name: string
    avatar_color?: string
    is_kids_profile?: boolean
    is_default?: boolean
  }) => api.post('/v1/users/me/profiles', data),
  updateProfile: (id: number, data: {
    name?: string
    avatar_color?: string
    is_kids_profile?: boolean
  }) => api.put(`/v1/users/me/profiles/${id}`, data),
  getSettings: () => api.get('/v1/settings/'),
  updateSettings: (data: Partial<{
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
  }>) => api.put('/v1/settings/', data),
}

// Media API
export const mediaAPI = {
  getMovies: (params?: { skip?: number; limit?: number; genre?: string }) =>
    api.get('/v1/media/movies', { params }),
  getMovie: (id: number) => api.get(`/v1/media/movies/${id}`),
  getTVShows: (params?: { skip?: number; limit?: number; genre?: string }) =>
    api.get('/v1/media/tv-shows', { params }),
  getTVShow: (id: number) => api.get(`/v1/media/tv-shows/${id}`),
  getSeasons: (tvShowId: number) =>
    api.get(`/v1/media/tv-shows/${tvShowId}/seasons`),
  getEpisodes: (seasonId: number) =>
    api.get(`/v1/media/seasons/${seasonId}/episodes`),
  getGenres: () => api.get('/v1/media/genres'),
  getCollections: () => api.get('/v1/media/collections'),
  getCollection: (id: number) => api.get(`/v1/media/collections/${id}`),
  search: (q: string) => api.get('/v1/media/search', { params: { q } }),
}

// Download API
export const downloadAPI = {
  getDownloads: (params?: { skip?: number; limit?: number; status?: string }) =>
    api.get('/v1/downloads/', { params }),
  createDownload: (data: {
    title: string
    media_type: string
    quality?: string
    download_url?: string
    movie_id?: number
    tv_show_id?: number
  }) => api.post('/v1/downloads/', data),
  updateDownload: (id: number, data: {
    status?: string
    progress?: number
    error_message?: string
  }) => api.put(`/v1/downloads/${id}`, data),
  deleteDownload: (id: number) => api.delete(`/v1/downloads/${id}`),
}

// Torrent API
export const torrentAPI = {
  getClient: () => api.get('/v1/torrents/client'),
  createClient: (data: {
    client_type: string
    host: string
    port: number
    username?: string
    password?: string
    base_path?: string
  }) => api.post('/v1/torrents/client', data),
  updateClient: (id: number, data: {
    client_type?: string
    host?: string
    port?: number
    username?: string
    password?: string
    base_path?: string
  }) => api.put(`/v1/torrents/client/${id}`, data),
  deleteClient: (id: number) => api.delete(`/v1/torrents/client/${id}`),
  testConnection: () => api.get('/v1/torrents/test'),
  addTorrent: (data: {
    magnet_uri?: string
    torrent_url?: string
    title?: string
    media_type?: string
    quality?: string
    save_path?: string
  }) => api.post('/v1/torrents/add', data),
  listDownloads: (params?: { skip?: number; limit?: number }) =>
    api.get('/v1/torrents/downloads', { params }),
  syncTorrents: () => api.post('/v1/torrents/sync'),
  removeDownload: (id: number, delete_files?: boolean) =>
    api.delete(`/v1/torrents/${id}`, { params: { delete_files } }),
}

// Activity API
export const activityAPI = {
  getActivity: (params?: { skip?: number; limit?: number }) =>
    api.get('/v1/activity/', { params }),
  createActivity: (data: {
    action: string
    entity_type: string
    entity_id?: number
    description?: string
  }) => api.post('/v1/activity/', data),
}

// Watchlist API
export const watchlistAPI = {
  getWatchlist: () => api.get('/v1/watchlist/'),
  addToWatchlist: (data: {
    movie_id?: number
    tv_show_id?: number
  }) => api.post('/v1/watchlist/', data),
  removeFromWatchlist: (id: number) => api.delete(`/v1/watchlist/${id}`),
}

// Watch progress API
export const watchProgressAPI = {
  getProgress: (params?: { skip?: number; limit?: number }) =>
    api.get('/v1/watch-progress/', { params }),
  updateProgress: (data: {
    movie_id?: number
    tv_show_id?: number
    season_id?: number
    episode_id?: number
    position_seconds?: number
    duration_seconds?: number
    completed?: boolean
  }) => api.post('/v1/watch-progress/', data),
}

// Tracked Media API (torrent monitoring)
export const trackedMediaAPI = {
  getTrackedMedia: (params?: {
    skip?: number
    limit?: number
    status?: string
  }) => api.get('/v1/tracked-media/', { params }),
  addTrackedMedia: (data: {
    title: string
    media_type: string
    imdb_id?: string
    tmdb_id?: number
    quality?: string
  }) => api.post('/v1/tracked-media/', data),
  updateTrackedMedia: (id: number, data: {
    title?: string
    media_type?: string
    imdb_id?: string
    tmdb_id?: number
    quality?: string
  }) => api.put(`/v1/tracked-media/${id}`, data),
  deleteTrackedMedia: (id: number) => api.delete(`/v1/tracked-media/${id}`),
}