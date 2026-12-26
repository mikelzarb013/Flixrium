// FLIXRIUM TV Show Detail Page
import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { mediaAPI } from '@/services/api'
import { TVShow } from '@/types'
import { Play, Star, Clock, Info, Download, ChevronLeft, Tv } from 'lucide-react'

export default function TVShowDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [show, setShow] = useState<TVShow | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadShow()
  }, [id])

  const loadShow = async () => {
    try {
      const res = await mediaAPI.getTVShow(Number(id))
      setShow(res.data)
    } catch (error) {
      console.error('Failed to load TV show', error)
    } finally {
      setLoading(false)
    }
  }

  if (!show) {
    return (
      <div className="min-h-screen flex items-center justify-center py-20">
        <p className="text-label-2">Loading TV show...</p>
      </div>
    )
  }

  return (
    <div className="min-h-screen relative">
      <div className="absolute inset-0 z-0">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: `url(https://images.unsplash.com/photo-1542763517-e2294929e5b9?auto=format&fit=crop&w=1920&q=80)` }}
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
          <div className="lg:col-span-4">
            <div className="aspect-[2/3] rounded-2xl overflow-hidden shadow-2xl shadow-black/60 border border-white/10">
              <img
                src="https://images.unsplash.com/photo-1542763517-e2294929e5b9?auto=format&fit=crop&w=600&q=80"
                alt={show.title}
                className="w-full h-full object-cover"
              />
            </div>
            <div className="mt-6 flex gap-3">
              <button className="btn-primary flex-1 flex items-center justify-center gap-2">
                <Play className="w-5 h-5" />
                Play Season 1
              </button>
              <button className="btn-secondary w-14 flex items-center justify-center">
                <Download className="w-5 h-5" />
              </button>
            </div>
          </div>

          <div className="lg:col-span-8 space-y-6">
            <div>
              <div className="flex flex-wrap gap-2 mb-3">
                {show.genres.map((genre) => (
                  <span
                    key={genre.id}
                    className="px-3 py-1 bg-white/10 border border-white/10 rounded-full text-[11px] font-medium text-label-2"
                  >
                    {genre.name}
                  </span>
                ))}
              </div>
              <h1 className="text-4xl md:text-5xl font-display font-bold tracking-tight text-white mb-4">
                {show.title}
              </h1>
              {show.tagline && (
                <p className="text-title-3 font-medium tracking-tight text-accent-400 mb-6">
                  {show.tagline}
                </p>
              )}
              <p className="text-callout text-label-2 leading-relaxed mb-6">
                {show.overview}
              </p>
              <div className="flex items-center gap-6 text-subhead text-label-2 mb-6">
                {show.first_air_date && (
                  <span className="flex items-center gap-2">
                    <Info className="w-4 h-4" />
                    <span>{new Date(show.first_air_date).toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric' })}</span>
                  </span>
                )}
                <span className="flex items-center gap-2">
                  <Tv className="w-4 h-4" />
                  <span>{show.number_of_seasons} Seasons</span>
                </span>
                <span className="flex items-center gap-2">
                  <Clock className="w-4 h-4" />
                  <span>{show.number_of_episodes} Episodes</span>
                </span>
                {show.vote_average && (
                  <span className="flex items-center gap-2">
                    <span className="w-2 h-2 rounded-full bg-green-400" />
                    <span>{show.vote_average.toFixed(1)}/10</span>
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

            <div className="glass-card p-6">
              <h3 className="text-headline font-semibold text-white mb-4">Details</h3>
              <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
                <div>
                  <p className="text-[11px] text-label-3 uppercase tracking-wider font-semibold">Network</p>
                  <p className="text-sm text-white">FLIXRIUM Originals</p>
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
                  <p className="text-sm text-white">TV-14</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}