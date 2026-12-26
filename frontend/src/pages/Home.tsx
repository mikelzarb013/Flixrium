// FLIXRIUM Home Page - Cinematic experience
import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { mediaAPI } from '@/services/api'
import { Movie, TVShow } from '@/types'

const DEMO_HERO = {
  title: 'The Midnight Garden',
  tagline: 'Some secrets bloom only at night.',
  overview:
    'A cinematic journey through a hidden garden that holds the key to a forgotten past. When a reclusive botanist discovers a mysterious garden that only appears at midnight, she uncovers secrets that will change everything.',
  backdrop_path: '/demo/backdrops/midnight-garden.jpg',
  poster_path: '/demo/posters/midnight-garden.jpg',
  vote_average: 8.4,
  release_date: 'March 15, 2024',
  runtime: 128,
  genres: ['Drama', 'Mystery'],
}

export default function Home() {
  const [movies, setMovies] = useState<Movie[]>([])
  const [tvShows, setTVShows] = useState<TVShow[]>([])
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    try {
      const [movieRes, showRes] = await Promise.all([
        mediaAPI.getMovies({ limit: 10 }),
        mediaAPI.getTVShows({ limit: 10 }),
      ])
      setMovies(movieRes.data)
      setTVShows(showRes.data)
    } catch (error) {
      console.error('Failed to load home data', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen relative">
      {/* Hero Background */}
      <div className="absolute inset-0 z-0">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: `url(https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=1920&q=80)` }}
        />
        <div className="absolute inset-0 bg-gradient-to-t from-midnight-900 via-midnight-900/80 to-transparent" />
      </div>

      <div className="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-8 pb-24">
        {/* Header */}
        <div className="flex flex-col md:flex-row md:items-center justify-between mb-12">
          <div className="flex items-center gap-3 mb-4 md:mb-0">
            <div className="w-10 h-10 rounded-xl bg-gradient-to-br from-accent-500 to-blue-600 flex items-center justify-center">
              <span className="text-white text-sm font-bold">F</span>
            </div>
            <span className="font-display text-2xl font-bold tracking-tight">FLIXRIUM</span>
          </div>
          <div className="flex gap-3">
            <button className="btn-ghost">Sign In</button>
          </div>
        </div>

        {/* Hero Section */}
        <div className="mb-16">
          <div className="flex flex-col md:flex-row gap-8 items-end">
            <div className="flex-1 max-w-md">
              <div className="w-32 h-48 rounded-2xl overflow-hidden shadow-2xl shadow-black/50 border border-white/10">
                <img
                  src="https://images.unsplash.com/photo-1617931612377-62722d079936?auto=format&fit=crop&w=400&q=80"
                  alt={DEMO_HERO.title}
                  className="w-full h-full object-cover"
                />
              </div>
              <div className="mt-4 flex flex-wrap gap-2">
                <span className="px-3 py-1 bg-accent-500/20 text-accent-400 text-xs font-semibold rounded-full border border-accent-500/30">
                  Drama
                </span>
                <span className="px-3 py-1 bg-accent-500/20 text-accent-400 text-xs font-semibold rounded-full border border-accent-500/30">
                  Mystery
                </span>
              </div>
            </div>
            <div className="flex-1 space-y-6">
              <h1 className="text-5xl md:text-6xl font-display font-bold tracking-tight text-white leading-tight">
                {DEMO_HERO.title}
              </h1>
              <p className="text-title-3 font-medium tracking-tight uppercase text-accent-400">
                {DEMO_HERO.tagline}
              </p>
              <p className="text-callout text-label-2 leading-relaxed">
                {DEMO_HERO.overview}
              </p>
              <div className="flex flex-wrap gap-4 text-subhead text-label-2">
                <span>{DEMO_HERO.release_date}</span>
                <span>·</span>
                <span>{DEMO_HERO.runtime} min</span>
                <span>·</span>
                <span>
                  <span className="flex items-center gap-1">
                    <span className="w-2 h-2 rounded-full bg-green-400" />
                    {DEMO_HERO.vote_average}
                  </span>
                </span>
              </div>
              <div className="flex gap-4 pt-4">
                <button className="btn-primary flex items-center gap-2 w-auto">
                  <svg
                    className="w-5 h-5"
                    fill="none"
                    stroke="currentColor"
                    viewBox="0 0 24 24"
                  >
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z"
                    />
                    <path
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      strokeWidth={2}
                      d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z"
                    />
                  </svg>
                  Play
                </button>
                <button className="btn-secondary w-auto">More Info</button>
              </div>
            </div>
          </div>
        </div>

        {/* Continue Watching */}
        <section className="mb-12">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-headline font-semibold text-white">Continue Watching</h2>
            <button className="text-label-2 text-sm hover:text-white">View All</button>
          </div>
          <div className="flex gap-4 overflow-x-auto pb-2 scrollbar-hide">
            {movies.slice(0, 4).map((movie) => (
              <div
                key={movie.id}
                className="flex-shrink-0 w-40 group cursor-pointer"
                onClick={() => navigate(`/movies/${movie.id}`)}
              >
                <div className="w-40 h-60 rounded-2xl overflow-hidden border border-white/10 group-hover:border-white/20 transition-all">
                  <img
                    src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=400&q=80"
                    alt={movie.title}
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                </div>
                <h3 className="mt-2 text-sm font-medium text-white truncate">{movie.title}</h3>
                <div className="w-full bg-white/10 h-1.5 rounded-full mt-1 overflow-hidden">
                  <div className="bg-accent-500 h-full rounded-full w-[60%]" />
                </div>
                <span className="text-[11px] text-label-3">60%</span>
              </div>
            ))}
          </div>
        </section>

        {/* Recently Added */}
        <section className="mb-12">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-headline font-semibold text-white">Recently Added</h2>
            <button className="text-label-2 text-sm hover:text-white">View All</button>
          </div>
          <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-6">
            {movies.slice(0, 6).map((movie) => (
              <div
                key={movie.id}
                className="group cursor-pointer"
                onClick={() => navigate(`/movies/${movie.id}`)}
              >
                <div className="aspect-[2/3] rounded-2xl overflow-hidden border border-white/10 bg-white/5 mb-3 group-hover:border-accent-500/50 group-hover:bg-white/10 transition-all">
                  <img
                    src="https://images.unsplash.com/photo-1536440136628-849c177e76a1?auto=format&fit=crop&w=400&q=80"
                    alt={movie.title}
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                </div>
                <h3 className="text-sm font-medium text-white line-clamp-1">{movie.title}</h3>
                <p className="text-[11px] text-label-3">{movie.release_date?.slice(0, 4) || '2024'}</p>
              </div>
            ))}
          </div>
        </section>

        {/* Collections */}
        <section className="mb-12">
          <div className="flex items-center justify-between mb-6">
            <h2 className="text-headline font-semibold text-white">Collections</h2>
          </div>
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
            {[1, 2, 3].map((i) => (
              <div key={i} className="glass-card cursor-pointer group">
                <div className="relative h-48 overflow-hidden">
                  <div className="absolute inset-0 bg-cover bg-center" style={{ backgroundImage: `url(https://images.unsplash.com/photo-1470252707529-747679656388?auto=format&fit=crop&w=800&q=80)` }} />
                  <div className="absolute inset-0 bg-gradient-to-t from-midnight-900 to-transparent" />
                </div>
                <div className="p-5">
                  <h3 className="text-headline font-semibold text-white">{i === 1 ? 'Sci-Fi Essentials' : i === 2 ? 'Drama Collection' : 'Action Hits'}</h3>
                  <p className="mt-1 text-caption-1 text-label-3">{i === 1 ? 'Journey to the stars' : i === 2 ? 'Powerful stories' : 'Thrilling adventures'}</p>
                </div>
              </div>
            ))}
          </div>
        </section>
      </div>
    </div>
  )
}