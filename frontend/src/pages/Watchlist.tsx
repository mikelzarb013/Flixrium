// FLIXRIUM Watchlist Page
import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { watchlistAPI } from '@/services/api'
import { Star, Play } from 'lucide-react'
import { WatchlistItem } from '@/types'

export default function Watchlist() {
  const [items, setItems] = useState<WatchlistItem[]>([])
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    loadWatchlist()
  }, [])

  const loadWatchlist = async () => {
    try {
      const res = await watchlistAPI.getWatchlist()
      setItems(res.data)
    } catch (error) {
      console.error('Failed to load watchlist', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center gap-4 mb-8">
          <div className="w-10 h-10 rounded-xl bg-accent-500/20 flex items-center justify-center">
            <Star className="w-5 h-5 text-accent-400" />
          </div>
          <h1 className="text-3xl font-display font-bold tracking-tight">Watchlist</h1>
        </div>

        {loading ? (
          <div className="flex flex-col items-center justify-center py-20">
            <p className="text-label-2">Loading watchlist...</p>
          </div>
        ) : items.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-20 text-center">
            <div className="w-20 h-20 bg-accent-500/10 rounded-full flex items-center justify-center mb-6">
              <Star className="w-10 h-10 text-accent-400" />
            </div>
            <h3 className="text-headline font-semibold text-white mb-2">Your watchlist is empty</h3>
            <p className="text-label-3 max-w-sm">Add movies and TV shows you want to watch later.</p>
          </div>
        ) : (
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-5 xl:grid-cols-6 gap-6">
            {items.map((item) => (
              <div key={item.id} className="group cursor-pointer">
                <div className="aspect-[2/3] rounded-2xl overflow-hidden border border-white/10 bg-white/5 mb-3 group-hover:border-accent-500/50 group-hover:bg-white/10 transition-all">
                  <img
                    src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=400&q=80"
                    alt="Watchlist item"
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                </div>
                <h3 className="text-sm font-medium text-white line-clamp-1">Saved Item</h3>
                <button
                  className="mt-2 w-full bg-accent-500 text-white text-xs font-semibold py-2 rounded-xl hover:bg-accent-400 transition-colors flex items-center justify-center gap-2"
                >
                  <Play className="w-3 h-3" /> Play
                </button>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}