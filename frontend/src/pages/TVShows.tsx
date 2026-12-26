// FLIXRIUM TV Shows Page
import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { mediaAPI } from '@/services/api'
import { trackedMediaAPI } from '@/services/api'
import { TVShow, Genre } from '@/types'
import { Plus, Magnet } from 'lucide-react'

export default function TVShows() {
  const [shows, setShows] = useState<TVShow[]>([])
  const [genres, setGenres] = useState<Genre[]>([])
  const [selectedGenre, setSelectedGenre] = useState<string>('')
  const [loading, setLoading] = useState(true)
  const [tracking, setTracking] = useState<Set<number>>(new Set())
  const navigate = useNavigate()

  useEffect(() => {
    loadData()
  }, [selectedGenre])

  const loadData = async () => {
    try {
      const [showRes, genreRes] = await Promise.all([
        mediaAPI.getTVShows({ limit: 50, genre: selectedGenre || undefined }),
        mediaAPI.getGenres(),
      ])
      setShows(showRes.data)
      setGenres(genreRes.data)

      // Load tracked media to show which items are already being tracked
      try {
        const trackedRes = await trackedMediaAPI.getTrackedMedia({ limit: 100 })
        const trackedTitles = new Set(
          trackedRes.data
            .filter((t: any) => t.media_type === 'tv_show')
            .map((t: any) => t.title)
        )
        setTracking(
          new Set(
            shows
              .filter((s) => trackedTitles.has(s.title))
              .map((s) => s.id)
          )
        )
      } catch (e) {
        // Ignore - tracking state is optional UI
      }
    } catch (error) {
      console.error('Failed to load TV shows', error)
    } finally {
      setLoading(false)
    }
  }

  const handleAddToTrack = async (e: React.MouseEvent, show: TVShow) => {
    e.stopPropagation()
    try {
      await trackedMediaAPI.addTrackedMedia({
        title: show.title,
        media_type: 'tv_show',
        tmdb_id: show.tmdb_id,
        imdb_id: show.imdb_id,
        quality: '1080p',
      })
      setTracking((prev) => new Set([...prev, show.id]))
    } catch (error: any) {
      if (error.response?.status === 400) {
        setTracking((prev) => new Set([...prev, show.id]))
      } else {
        console.error('Failed to add to track', error)
      }
    }
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center gap-4 mb-8">
          <h1 className="text-3xl font-display font-bold tracking-tight">TV Shows</h1>
          {shows.length === 0 && !loading && (
            <span className="px-4 py-1.5 bg-amber-500/10 border border-amber-500/20 rounded-full text-amber-400 text-xs font-medium">
              Empty library — add TV shows to start tracking
            </span>
          )}
        </div>

        <div className="flex gap-3 mb-8 overflow-x-auto pb-2 scrollbar-hide">
          <button
            onClick={() => setSelectedGenre('')}
            className={`px-5 py-2 rounded-full text-sm font-medium transition-all ${
              !selectedGenre
                ? 'bg-accent-500 text-white shadow-lg shadow-accent-500/30'
                : 'bg-white/10 border border-white/10 text-label-2 hover:bg-white/20'
            }`}
          >
            All Genres
          </button>
          {genres.map((genre) => (
            <button
              key={genre.id}
              onClick={() => setSelectedGenre(genre.slug)}
              className={`px-5 py-2 rounded-full text-sm font-medium transition-all ${
                selectedGenre === genre.slug
                  ? 'bg-accent-500 text-white shadow-lg shadow-accent-500/30'
                  : 'bg-white/10 border border-white/10 text-label-2 hover:bg-white/20'
              }`}
            >
              {genre.name}
            </button>
          ))}
        </div>

        {loading ? (
          <div className="flex flex-col items-center justify-center py-20">
            <p className="text-label-2">Loading TV shows...</p>
          </div>
        ) : shows.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-24 text-center">
            <div className="w-20 h-20 bg-white/5 rounded-2xl flex items-center justify-center mb-6">
              <Magnet className="w-10 h-10 text-accent-400" />
            </div>
            <h3 className="text-headline font-semibold text-white mb-2">No TV Shows Yet</h3>
            <p className="text-label-3 max-w-sm mb-8">
              Your library is empty. Add TV shows you want to track for torrents.
            </p>
            <button
              onClick={() => navigate('/discover')}
              className="px-6 py-3 bg-accent-600 hover:bg-accent-700 text-white rounded-xl text-sm font-medium transition-colors"
            >
              Browse Discover
            </button>
          </div>
        ) : (
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-6">
            {shows.map((show) => (
              <div key={show.id} className="group relative">
                <div
                  className="cursor-pointer group-hover:scale-[1.02] transition-transform duration-300"
                  onClick={() => navigate(`/tv-shows/${show.id}`)}
                >
                  <div className="aspect-[2/3] rounded-2xl overflow-hidden border border-white/10 bg-white/5 mb-3 group-hover:border-accent-500/50 group-hover:bg-white/10 transition-all duration-300">
                    <img
                      src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=400&q=80"
                      alt={show.title}
                      className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                    />
                    <div className="absolute inset-0 bg-black/40 group-hover:bg-black/20 transition-all flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity duration-300">
                      <div className="w-12 h-12 bg-accent-500 rounded-full flex items-center justify-center shadow-lg">
                        <span className="text-white text-sm">▶</span>
                      </div>
                    </div>
                  </div>
                  <h3 className="text-sm font-medium text-white line-clamp-1">{show.title}</h3>
                  <p className="text-[11px] text-label-3">{show.genres.map(g => g.name).join(', ')}</p>
                  <div className="flex items-center gap-1 mt-1">
                    <span className="w-1.5 h-1.5 rounded-full bg-green-400" />
                    <span className="text-[11px] font-medium text-label-2">{show.vote_average?.toFixed(1) || 'N/A'}</span>
                  </div>
                </div>

                {/* Add to Track Button */}
                <button
                  onClick={(e) => handleAddToTrack(e, show)}
                  disabled={tracking.has(show.id)}
                  className={`w-full px-3 py-2 rounded-lg text-sm font-medium transition-all flex items-center justify-center gap-2 ${
                    tracking.has(show.id)
                      ? 'bg-accent-500 text-white shadow-lg shadow-accent-500/30'
                      : 'bg-white/10 border border-white/10 text-label-2 hover:bg-white/20 hover:text-white'
                  }`}
                >
                  {tracking.has(show.id) ? (
                    <>
                      <Magnet className="w-3.5 h-3.5" />
                      <span className="text-[10px]">Tracking</span>
                    </>
                  ) : (
                    <>
                      <Plus className="w-3.5 h-3.5" />
                      <span className="text-[10px]">Track</span>
                    </>
                  )}
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}