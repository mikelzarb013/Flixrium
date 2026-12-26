// FLIXRIUM Discover Page
import { useState, useEffect } from 'react'
import { mediaAPI } from '@/services/api'
import { Movie, TVShow } from '@/types'

export default function Discover() {
  const [trending, setTrending] = useState<Movie[]>([])
  const [popularShows, setPopularShows] = useState<TVShow[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const [movieRes, showRes] = await Promise.all([
        mediaAPI.getMovies({ limit: 20 }),
        mediaAPI.getTVShows({ limit: 20 }),
      ])
      setTrending(movieRes.data)
      setPopularShows(showRes.data)
    } catch (error) {
      console.error('Failed to load discover data', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <h1 className="text-3xl font-display font-bold tracking-tight mb-8">Discover</h1>

        <div className="space-y-16">
          <section>
            <h2 className="text-headline font-semibold text-white mb-6">Trending Movies</h2>
            <div className="flex gap-4 overflow-x-auto pb-4 scrollbar-hide">
              {trending.map((movie) => (
                <div key={movie.id} className="flex-shrink-0 w-72 group">
                  <div className="aspect-[16/9] rounded-2xl overflow-hidden border border-white/10 mb-4 group-hover:border-accent-500/50 transition-all">
                    <img
                      src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=800&q=80"
                      alt={movie.title}
                      className="w-full h-full object-cover"
                    />
                  </div>
                  <h3 className="text-sm font-medium text-white">{movie.title}</h3>
                  <p className="text-[11px] text-label-3">{movie.genres.map(g => g.name).join(', ')}</p>
                </div>
              ))}
            </div>
          </section>

          <section>
            <h2 className="text-headline font-semibold text-white mb-6">Popular TV Shows</h2>
            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 gap-6">
              {popularShows.map((show) => (
                <div key={show.id} className="group">
                  <div className="aspect-[2/3] rounded-2xl overflow-hidden border border-white/10 mb-3 group-hover:border-accent-500/50 group-hover:bg-white/10 transition-all">
                    <img
                      src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=400&q=80"
                      alt={show.title}
                      className="w-full h-full object-cover"
                    />
                  </div>
                  <h3 className="text-sm font-medium text-white line-clamp-1">{show.title}</h3>
                  <p className="text-[11px] text-label-3">{show.genres.map(g => g.name).join(', ')}</p>
                </div>
              ))}
            </div>
          </section>
        </div>
      </div>
    </div>
  )
}