// FLIXRIUM Watch Page - Stream downloaded movies
import { useState, useEffect, useRef } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { mediaAPI } from '@/services/api'
import { downloadAPI } from '@/services/api'
import {
  ChevronLeft,
  Play,
  Pause,
  Volume2,
  VolumeX,
  Maximize,
  Minimize,
  Download,
  AlertTriangle,
  Clock,
  Download as DownloadIcon,
} from 'lucide-react'
import { useAuth } from '@/context/AuthContext'

export default function Watch() {
  const { id } = useParams()
  const navigate = useNavigate()
  const { token } = useAuth()
  const [movie, setMovie] = useState<any>(null)
  const [loading, setLoading] = useState(true)
  const [downloads, setDownloads] = useState<any[]>([])
  const [error, setError] = useState<string | null>(null)
  const [isPaused, setIsPaused] = useState(false)
  const [volume, setVolume] = useState(1)
  const [isFullscreen, setIsFullscreen] = useState(false)
  const [showControls, setShowControls] = useState(true)

  const videoRef = useRef<HTMLVideoElement>(null)
  const controlsTimeoutRef = useRef<NodeJS.Timeout | null>(null)

  useEffect(() => {
    loadMovie()
    loadDownloads()
  }, [id])

  const loadMovie = async () => {
    try {
      const res = await mediaAPI.getMovie(Number(id))
      setMovie(res.data)
    } catch (error) {
      console.error('Failed to load movie', error)
      setError('Failed to load movie details')
    } finally {
      setLoading(false)
  }
  }

  const loadDownloads = async () => {
    try {
      const res = await downloadAPI.getDownloads({ limit: 50 })
      setDownloads(res.data)
    } catch (error) {
      console.error('Failed to load downloads', error)
    }
  }

  const movieDownload = downloads.find(
    (d) => d.movie_id === Number(id) || d.title === movie?.title
  )

  const isCompleted = movieDownload?.status === 'completed'
  const isDownloading = movieDownload?.status === 'downloading'
  const downloadProgress = movieDownload?.progress || 0

  const togglePlay = () => {
    if (!videoRef.current) return
    if (isPaused) {
      videoRef.current.play()
      setIsPaused(false)
    } else {
      videoRef.current.pause()
      setIsPaused(true)
    }
  }

  const handleFullscreen = () => {
    if (!videoRef.current) return
    if (isFullscreen) {
      if (document.exitFullscreen) document.exitFullscreen()
    } else {
      if (videoRef.current.requestFullscreen) videoRef.current.requestFullscreen()
    }
    setIsFullscreen(!isFullscreen)
  }

  const resetControlsTimer = () => {
    if (controlsTimeoutRef.current) clearTimeout(controlsTimeoutRef.current)
    setShowControls(true)
    controlsTimeoutRef.current = setTimeout(() => setShowControls(false), 3000)
  }

  if (!movie) {
    return (
      <div className="min-h-screen flex items-center justify-center py-20">
        <p className="text-label-2">Loading movie...</p>
      </div>
    )
  }

  const hasTorrentSource = !!movie.torrent_info?.magnet_uri
  const streamUrl = movie.id ? `/api/v1/downloads/${movie.id}/stream` : null

  return (
    <div className="min-h-screen bg-black">
      {/* Header */}
      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center gap-4 mb-6">
          <button
            onClick={() => navigate(-1)}
            className="flex items-center gap-2 text-label-2 hover:text-white transition-colors"
          >
            <ChevronLeft className="w-4 h-4" />
            <span>Back</span>
          </button>
          <div className="flex-1"></div>
          <h1 className="text-2xl font-display font-bold tracking-tight text-white">
            {movie.title}
          </h1>
        </div>

        {/* Not available state */}
        {!hasTorrentSource && !isCompleted && (
          <div className="flex flex-col items-center justify-center h-[60vh] text-center">
            <div className="w-16 h-16 bg-amber-500/20 rounded-full flex items-center justify-center mb-4">
              <AlertTriangle className="w-8 h-8 text-amber-400" />
            </div>
            <h3 className="text-headline font-semibold text-white mb-2">Not Available for Streaming</h3>
            <p className="text-label-3 max-w-sm mb-6">
              This movie doesn't have a torrent source configured. Add it to downloads first.
            </p>
            <button
              onClick={() => navigate(-1)}
              className="px-6 py-2 bg-accent-600 hover:bg-accent-700 text-white rounded-xl text-sm font-medium"
            >
              Back to Movies
            </button>
          </div>
        )}

        {/* Video Player */}
        {(hasTorrentSource || isCompleted) && (
          <div className="relative aspect-video w-full max-w-4xl mx-auto bg-black rounded-2xl overflow-hidden shadow-2xl shadow-black/80">
            {!isCompleted && (
              <div className="absolute inset-0 flex flex-col items-center justify-center bg-black/80 z-10">
                <div className="relative w-24 h-24 mb-6">
                  <div className="absolute inset-0 rounded-full border-4 border-white/10"></div>
                  <div
                    className="absolute inset-0 rounded-full border-4 border-t-accent-500 animate-spin"
                    style={{ transform: `rotate(${downloadProgress * 3.6}deg)` }}
                  ></div>
                  <div className="absolute inset-0 flex items-center justify-center">
                    <span className="text-xl font-bold text-accent-400">{downloadProgress}%</span>
                  </div>
                </div>
                <h3 className="text-headline font-semibold text-white mb-2">
                  Downloading...
                </h3>
                <p className="text-label-3 mb-6">
                  {isDownloading
                    ? 'Download in progress. Start watching once enough has downloaded.'
                    : 'Waiting to start download.'}
                </p>
                {movieDownload && (
                  <div className="flex items-center gap-4 text-label-3 text-sm">
                    <span>{Math.round((movieDownload.downloaded_bytes || 0) / (1024 * 1024 * 1024) * 10) / 10} GB</span>
                    <span className="w-px h-4 bg-white/20"></span>
                    <span>ETA: calculating...</span>
                  </div>
                )}
                <button
                  onClick={() => navigate('/downloads')}
                  className="px-6 py-2.5 bg-accent-600 hover:bg-accent-700 text-white rounded-xl text-sm font-medium transition-colors"
                >
                  <DownloadIcon className="w-4 h-4 mr-2" /> View Downloads
                </button>
              </div>
            )}

            {isCompleted && (
              <>
                <video
                  ref={videoRef}
                  className="w-full h-full bg-black"
                  src={streamUrl}
                  onPlay={() => setIsPaused(false)}
                  onPause={() => setIsPaused(true)}
                  onEnded={() => setIsPaused(true)}
                  onTimeUpdate={resetControlsTimer}
                  onClick={resetControlsTimer}
                />
                {/* Controls Overlay */}
                <div
                  className={`absolute inset-0 flex flex-col justify-between p-4 ${
                    showControls ? 'bg-gradient-to-t from-black/80 via-transparent to-black/40' : ''
                  } z-20`}
                  onMouseMove={resetControlsTimer}
                >
                  {/* Top Bar */}
                  <div className="flex items-center justify-between">
                    <div className="flex items-center gap-3 bg-black/50 px-3 py-1 rounded-full backdrop-blur-sm">
                      <span className="text-[11px] font-medium text-white">{movie.title}</span>
                      <span className="w-2 h-2 rounded-full bg-green-400 animate-pulse" />
                    </div>
                    <button
                      onClick={handleFullscreen}
                      className="p-2 bg-white/10 hover:bg-white/20 rounded-lg text-white transition-colors"
                    >
                      {isFullscreen ? <Minimize className="w-5 h-5" /> : <Maximize className="w-5 h-5" />}
                    </button>
                  </div>

                  {/* Bottom Controls */}
                  <div className="mt-4 flex items-center gap-4">
                    <button
                      onClick={togglePlay}
                      className="p-4 bg-white/10 hover:bg-white/20 rounded-xl text-white transition-colors"
                    >
                      {isPaused ? <Play className="w-6 h-6" /> : <Pause className="w-6 h-6" />}
                    </button>

                    <div className="flex-1">
                      <div className="flex items-center gap-2 mb-2">
                        <span className="text-[11px] text-label-3 w-16">
                          {videoRef.current
                            ? new Date(videoRef.current.currentTime * 1000)
                                .toISOString()
                                .substr(11, 8)
                            : '0:00'}
                        </span>
                        <span className="text-[11px] text-label-3 w-16 text-right">
                          {videoRef.current
                            ? new Date(videoRef.current.duration * 1000)
                                .toISOString()
                                .substr(11, 8)
                            : '0:00'}
                        </span>
                      </div>
                      <input
                        type="range"
                        min="0"
                        max={videoRef.current?.duration || 100}
                        value={videoRef.current?.currentTime || 0}
                        onChange={(e) => {
                          if (videoRef.current) {
                            videoRef.current.currentTime = Number(e.target.value)
                          }
                        }}
                        className="w-full h-1 bg-white/20 rounded-lg appearance-none cursor-pointer accent-accent-500"
                      />
                    </div>

                    <div className="flex items-center gap-2">
                      <button
                        onClick={() => {
                          const newVol = volume === 0 ? 1 : 0
                          setVolume(newVol)
                          if (videoRef.current) videoRef.current.volume = newVol
                        }}
                        className="p-2 bg-white/10 hover:bg-white/20 rounded-lg text-white transition-colors"
                      >
                        {volume === 0 ? <VolumeX className="w-5 h-5" /> : <Volume2 className="w-5 h-5" />}
                      </button>
                      <input
                        type="range"
                        min="0"
                        max="1"
                        step="0.1"
                        value={volume}
                        onChange={(e) => {
                          const newVol = Number(e.target.value)
                          setVolume(newVol)
                          if (videoRef.current) videoRef.current.volume = newVol
                        }}
                        className="w-24 h-1 bg-white/20 rounded-lg appearance-none cursor-pointer accent-accent-500"
                      />
                    </div>
                  </div>
                </div>
              </>
            )}
          </div>
        )}

        {/* Movie Info */}
        <div className="mt-8 space-y-6">
          <div className="flex flex-wrap gap-2 mb-3">
            {movie.genres.map((genre: any) => (
              <span
                key={genre.id}
                className="px-3 py-1 bg-white/10 border border-white/10 rounded-full text-[11px] font-medium text-label-2"
              >
                {genre.name}
              </span>
            ))}
          </div>

          {movieDownload && (
            <div className="glass-card p-6">
              <h3 className="text-headline font-semibold text-white mb-4 flex items-center gap-2">
                <Clock className="w-5 h-5 text-accent-400" />
                Download Status
              </h3>
              <div className="space-y-3">
                <div className="flex justify-between">
                  <span className="text-[11px] text-label-3">Status</span>
                  <span
                    className={`px-2.5 py-0.5 rounded-full text-[10px] font-semibold border ${
                      movieDownload.status === 'completed'
                        ? 'bg-green-500/20 text-green-400 border-green-500/30'
                        : movieDownload.status === 'downloading'
                        ? 'bg-accent-500/20 text-accent-400 border-accent-500/30'
                        : 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30'
                    }`}
                  >
                    {movieDownload.status}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-[11px] text-label-3">Progress</span>
                  <span className="text-accent-400 font-medium">{downloadProgress.toFixed(0)}%</span>
                </div>
                <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                  <div
                    className="h-full bg-accent-500 rounded-full transition-all duration-500"
                    style={{ width: `${downloadProgress}%` }}
                  />
                </div>
              </div>
            </div>
          )}

          <div className="glass-card p-6">
            <h3 className="text-headline font-semibold text-white mb-4">Details</h3>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
              <div>
                <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Released</p>
                <p className="text-sm text-white">
                  {movie.release_date ? new Date(movie.release_date).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' }) : 'N/A'}
                </p>
              </div>
              <div>
                <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Runtime</p>
                <p className="text-sm text-white">{movie.runtime} min</p>
              </div>
              <div>
                <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Rating</p>
                <p className="text-sm text-white">
                  {movie.vote_average ? movie.vote_average.toFixed(1) + '/10' : 'N/A'}
                </p>
              </div>
              <div>
                <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Source</p>
                <p className="text-sm text-white">FLIXRIUM Demo</p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {error && (
        <div className="fixed top-4 left-1/2 -translate-x-1/2 z-50 p-4 bg-red-500/20 border border-red-500/30 rounded-xl text-red-400 text-sm backdrop-blur-md">
          {error}
        </div>
      )}
    </div>
  )
}