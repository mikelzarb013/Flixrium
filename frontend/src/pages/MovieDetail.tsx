// FLIXRIUM Movie Detail Page
import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { mediaAPI } from '@/services/api'
import { torrentAPI } from '@/services/api'
import { trackedMediaAPI } from '@/services/api'
import { Movie } from '@/types'
import {
  Play,
  Star,
  Clock,
  Info,
  Download,
  ChevronLeft,
  AlertTriangle,
  Magnet,
  PlayCircle,
  Plus,
} from 'lucide-react'

export default function MovieDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [movie, setMovie] = useState<Movie | null>(null)
  const [loading, setLoading] = useState(true)
  const [downloading, setDownloading] = useState(false)
  const [quality, setQuality] = useState('1080p')
  const [error, setError] = useState<string | null>(null)
  const [isTracking, setIsTracking] = useState(false)

  useEffect(() => {
    loadMovie()
    checkTracking()
  }, [id])

  const loadMovie = async () => {
    try {
      const res = await mediaAPI.getMovie(Number(id))
      setMovie(res.data)
      // Set default quality from available options
      if (res.data.torrent_info?.quality_options?.includes('1080p')) {
        setQuality('1080p')
      } else if (res.data.torrent_info?.quality_options?.[0]) {
        setQuality(res.data.torrent_info.quality_options[0])
      }
    } catch (error) {
      console.error('Failed to load movie', error)
    } finally {
      setLoading(false)
    }
  }

  const checkTracking = async () => {
    try {
      const res = await trackedMediaAPI.getTrackedMedia({ limit: 100 })
      const alreadyTracked = res.data.some(
        (t: any) => t.media_type === 'movie' && t.title === movie?.title
      )
      setIsTracking(alreadyTracked)
    } catch (e) {
      // Ignore
    }
  }

  const handleTrack = async () => {
    if (!movie) return
    try {
      await trackedMediaAPI.addTrackedMedia({
        title: movie.title,
        media_type: 'movie',
        tmdb_id: movie.tmdb_id,
        imdb_id: movie.imdb_id,
        quality,
      })
      setIsTracking(true)
    } catch (err: any) {
      if (err.response?.status === 400) {
        setIsTracking(true)
      } else {
        setError(err.response?.data?.detail || 'Failed to add to tracking')
      }
    }
  }

  const handleDownload = async () => {
    if (!movie?.torrent_info?.magnet_uri) {
      setError('No torrent source available for this movie')
      return
    }
    if (!quality) return

    setDownloading(true)
    setError(null)
    try {
      await torrentAPI.addTorrent({
        magnet_uri: movie.torrent_info.magnet_uri,
        title: movie.title,
        media_type: 'movie',
        quality,
      })
      navigate('/downloads')
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to start download')
    } finally {
      setDownloading(false)
    }
  }

  if (!movie) {
    return (
      <div className="min-h-screen flex items-center justify-center py-20">
        <p className="text-label-2">Loading movie...</p>
      </div>
    )
  }

  const hasTorrentSource = !!movie.torrent_info?.magnet_uri

  return (
    <div className="min-h-screen relative">
      {/* Background */}
      <div className="absolute inset-0 z-0">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: `url(https://images.unsplash.com/photo-1440405660210-a20c4875ce1c?auto=format&fit=crop&w=1920&q=80)` }}
        />
        <div className="absolute inset-0 bg-gradient-to-t from-midnight-900 via-midnight-900/40 to-transparent" />
      </div>

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <button
          onClick={() => navigate(-1)}
          className="mb-8 flex items-center gap-2 text-label-2 hover:text-white transition-colors"
        >
          <ChevronLeft className="w-4 h-4" />
          <span>Back</span>
        </button>

        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
          {/* Poster */}
          <div className="lg:col-span-4">
            <div className="aspect-[2/3] rounded-2xl overflow-hidden shadow-2xl shadow-black/60 border border-white/10">
              <img
                src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=600&q=80"
                alt={movie.title}
                className="w-full h-full object-cover"
              />
            </div>
            <div className="mt-6 flex gap-3">
              <button
                onClick={() => navigate(`/watch/${movie.id}`)}
                disabled={!hasTorrentSource}
                className={`btn-primary flex-1 flex items-center justify-center gap-2 ${
                  !hasTorrentSource ? 'opacity-50 cursor-not-allowed' : ''
                }`}
              >
                <PlayCircle className="w-5 h-5" />
                Watch
              </button>
              <button
                className="btn-secondary w-14 flex items-center justify-center"
                title="Download"
              >
                <Download className="w-5 h-5" />
              </button>
            </div>

            {!hasTorrentSource && (
              <div className="mt-4 p-4 bg-amber-500/10 border border-amber-500/20 rounded-xl text-amber-300 text-xs text-center">
                <AlertTriangle className="w-4 h-4 mx-auto mb-2" />
                No torrent source available
              </div>
            )}
          </div>

          {/* Details */}
          <div className="lg:col-span-8 space-y-6">
            <div>
              <div className="flex flex-wrap gap-2 mb-3">
                {movie.genres.map((genre) => (
                  <span
                    key={genre.id}
                    className="px-3 py-1 bg-white/10 border border-white/10 rounded-full text-[11px] font-medium text-label-2"
                  >
                    {genre.name}
                  </span>
                ))}
              </div>
              <h1 className="text-4xl md:text-5xl font-display font-bold tracking-tight text-white mb-4">
                {movie.title}
              </h1>
              {movie.tagline && (
                <p className="text-title-3 font-medium tracking-tight text-accent-400 mb-6">
                  {movie.tagline}
                </p>
              )}
              <p className="text-callout text-label-2 leading-relaxed mb-6">
                {movie.overview}
              </p>
              <div className="flex items-center gap-6 text-subhead text-label-2 mb-6">
                {movie.release_date && (
                  <span className="flex items-center gap-2">
                    <Info className="w-4 h-4" />
                    <span>{new Date(movie.release_date).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })}</span>
                  </span>
                )}
                {movie.runtime && (
                  <span className="flex items-center gap-2">
                    <Clock className="w-4 h-4" />
                    <span>{movie.runtime} min</span>
                  </span>
                )}
                {movie.vote_average && (
                  <span className="flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-green-400" />
                    <span>{movie.vote_average.toFixed(1)}/10</span>
                  </span>
                )}
              </div>

              {/* Download Section */}
              {hasTorrentSource && (
                <div className="glass-card p-6 mb-6">
                  <h3 className="text-headline font-semibold text-white mb-4 flex items-center gap-2">
                    <Magnet className="w-5 h-5 text-accent-400" />
                    Download Movie
                  </h3>
                  <div className="space-y-4">
                    <div>
                      <label className="block text-[11px] text-label-3 uppercase tracking-wider mb-2 font-semibold">
                        Quality
                      </label>
                      <div className="flex gap-2">
                        {(movie.torrent_info.quality_options || ['1080p']).map((q) => (
                          <button
                            key={q}
                            onClick={() => setQuality(q)}
                            className={`px-4 py-2 rounded-xl text-sm font-medium transition-all ${
                              quality === q
                                ? 'bg-accent-600 text-white border border-accent-400'
                                : 'bg-white/10 text-label-2 border border-white/10 hover:bg-white/20 hover:text-white'
                            }`}
                          >
                            {q}
                          </button>
                        ))}
                      </div>
                    </div>
                    <button
                      onClick={handleDownload}
                      disabled={downloading}
                      className="w-full py-4 bg-accent-600 hover:bg-accent-700 disabled:bg-accent-600/50 text-white rounded-xl font-semibold transition-colors flex items-center justify-center gap-2"
                    >
                      {downloading ? (
                        <span>
                          <Magnet className="w-5 h-5 animate-spin" />
                          Starting Download...
                        </span>
                      ) : (
                        <span>
                          <Download className="w-5 h-5" />
                          Start Download ({quality})
                        </span>
                      )}
                    </button>
                    <p className="text-[11px] text-label-3">
                      This will add the movie to your download queue via your configured torrent client.
                    </p>
                  </div>
                </div>
              )}

              <div className="flex gap-3">
                <button
                  onClick={handleTrack}
                  disabled={isTracking}
                  className={`flex-1 flex items-center justify-center gap-2 px-4 py-3 rounded-xl text-sm font-medium transition-all ${
                    isTracking
                      ? 'bg-accent-500 text-white shadow-lg shadow-accent-500/30'
                      : 'bg-white/10 border border-white/10 text-label-2 hover:bg-white/20 hover:text-white'
                  }`}
                >
                  {isTracking ? (
                    <Magnet className="w-5 h-5" />
                  ) : (
                    <Plus className="w-5 h-5" />
                  )}
                  {isTracking ? 'Tracking' : 'Track for Torrents'}
                </button>
                <button className="btn-secondary flex-1 flex items-center justify-center gap-2">
                  <Star className="w-5 h-5" />
                  Add to Watchlist
                </button>
                {!hasTorrentSource && (
                  <button
                    className="btn-ghost flex-1 flex items-center justify-center gap-2 opacity-50 cursor-not-allowed"
                    title="No torrent source available"
                  >
                    <Download className="w-5 h-5" />
                    Download
                  </button>
                )}
              </div>
            </div>

            {/* Cast & Crew Placeholder */}
            <div className="glass-card p-6">
              <h3 className="text-headline font-semibold text-white mb-4">Details</h3>
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
                <div>
                  <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Studio</p>
                  <p className="text-sm text-white">FLIXRIUM Studios</p>
                </div>
                <div>
                  <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Language</p>
                  <p className="text-sm text-white">English</p>
                </div>
                <div>
                  <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Country</p>
                  <p className="text-sm text-white">United States</p>
                </div>
                <div>
                  <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Rating</p>
                  <p className="text-sm text-white">PG-13</p>
                </div>
              </div>
            </div>

            {error && (
              <div className="p-4 bg-red-500/10 border border-red-500/20 rounded-xl text-red-400 text-sm">
                {error}
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  )
}