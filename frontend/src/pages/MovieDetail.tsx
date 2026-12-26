// FLIXRIUM Movie Detail Page
import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { mediaAPI } from '@/services/api'
import { Movie } from '@/types'
import { Play, Star, Clock, Info, Download, ChevronLeft } from 'lucide-react'

export default function MovieDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [movie, setMovie] = useState<Movie | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadMovie()
  }, [id])

  const loadMovie = async () => {
    try {
      const res = await mediaAPI.getMovie(Number(id))
      setMovie(res.data)
    } catch (error) {
      console.error('Failed to load movie', error)
    } finally {
      setLoading(false)
    }
  }

  if (!movie) {
    return (
      <div className="min-h-screen flex items-center justify-center py-20">
        <p className="text-label-2">Loading movie...</p>
      </div>
    )
  }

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
              <button className="btn-primary flex-1 flex items-center justify-center gap-2">
                <Play className="w-5 h-5" />
                Play
              </button>
              <button className="btn-secondary w-14 flex items-center justify-center">
                <Download className="w-5 h-5" />
              </button>
            </div>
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
              <div className="flex gap-3">
                <button className="btn-secondary flex-1 flex items-center justify-center gap-2">
                  <Star className="w-5 h-5" />
                  Add to Watchlist
                </button>
                <button className="btn-ghost flex-1 flex items-center justify-center gap-2">
                  <Download className="w-5 h-5" />
                  Download
                </button>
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
          </div>
        </div>
      </div>
    </div>
  )
}