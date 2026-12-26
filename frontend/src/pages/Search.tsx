// FLIXRIUM Global Search Page
import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { Search } from 'lucide-react'
import { mediaAPI } from '@/services/api'
import { SearchResult, Movie, TVShow, Collection } from '@/types'

export default function Search() {
  const [query, setQuery] = useState('')
  const [results, setResults] = useState<SearchResult>({
    movies: [],
    tv_shows: [],
    collections: [],
  })
  const [loading, setLoading] = useState(false)
  const navigate = useNavigate()

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!query.trim()) return
    setLoading(true)
    try {
      const res = await mediaAPI.search(query)
      setResults(res.data)
    } catch (error) {
      console.error('Search failed', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center gap-4 mb-8">
          <h1 className="text-3xl font-display font-bold tracking-tight">Search</h1>
        </div>

        <form onSubmit={handleSearch} className="mb-8">
          <div className="relative">
            <Search className="absolute left-4 top-1/2 -translate-y-1/2 w-5 h-5 text-label-3" />
            <input
              type="text"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Search movies, TV shows, collections..."
              className="input-field pl-11"
              autoFocus
            />
          </div>
        </form>

        {loading ? (
          <div className="flex flex-col items-center justify-center py-20">
            <p className="text-label-2">Searching...</p>
          </div>
        ) : query.trim() ? (
          <div className="space-y-12">
            {results.movies.length > 0 && (
              <section>
                <h2 className="text-headline font-semibold text-white mb-6">Movies</h2>
                <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-6">
                  {results.movies.map((movie) => (
                    <div
                      key={movie.id}
                      className="group cursor-pointer"
                      onClick={() => navigate(`/movies/${movie.id}`)}
                    >
                      <div className="aspect-[2/3] rounded-2xl overflow-hidden border border-white/10 mb-3 group-hover:border-accent-500/50 transition-all">
                        <img
                          src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=400&q=80"
                          alt={movie.title}
                          className="w-full h-full object-cover"
                        />
                      </div>
                      <h3 className="text-sm font-medium text-white line-clamp-1">{movie.title}</h3>
                    </div>
                  ))}
                </div>
              </section>
            )}

            {results.tv_shows.length > 0 && (
              <section>
                <h2 className="text-headline font-semibold text-white mb-6">TV Shows</h2>
                <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-6">
                  {results.tv_shows.map((show) => (
                    <div
                      key={show.id}
                      className="group cursor-pointer"
                      onClick={() => navigate(`/tv-shows/${show.id}`)}
                    >
                      <div className="aspect-[2/3] rounded-2xl overflow-hidden border border-white/10 mb-3 group-hover:border-accent-500/50 transition-all">
                        <img
                          src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=400&q=80"
                          alt={show.title}
                          className="w-full h-full object-cover"
                        />
                      </div>
                      <h3 className="text-sm font-medium text-white line-clamp-1">{show.title}</h3>
                    </div>
                  ))}
                </div>
              </section>
            )}

            {results.collections.length > 0 && (
              <section>
                <h2 className="text-headline font-semibold text-white mb-6">Collections</h2>
                <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
                  {results.collections.map((collection) => (
                    <div key={collection.id} className="glass-card cursor-pointer p-5">
                      <h3 className="text-headline font-semibold text-white">{collection.title}</h3>
                      <p className="mt-1 text-caption-1 text-label-3">{collection.description || 'A curated collection'}</p>
                    </div>
                  ))}
                </div>
              </section>
            )}

            {!results.movies.length && !results.tv_shows.length && !results.collections.length && (
              <div className="text-center py-20">
                <p className="text-label-2">No results found for "{query}"</p>
              </div>
            )}
          </div>
        ) : null}
      </div>
    </div>
  )
}