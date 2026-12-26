// FLIXRIUM Main Application
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import { useAuth } from '@/context/AuthContext'
import { AuthProvider } from '@/context/AuthContext'
import { Sidebar } from '@/components/layout/Sidebar'
import { MobileTabBar } from '@/components/layout/MobileTabBar'

// Pages
import Home from '@/pages/Home'
import Movies from '@/pages/Movies'
import TVShows from '@/pages/TVShows'
import Discover from '@/pages/Discover'
import Search from '@/pages/Search'
import Downloads from '@/pages/Downloads'
import Activity from '@/pages/Activity'
import Watchlist from '@/pages/Watchlist'
import Settings from '@/pages/Settings'
import MovieDetail from '@/pages/MovieDetail'
import TVShowDetail from '@/pages/TVShowDetail'
import Watch from '@/pages/Watch'
import TrackedMedia from '@/pages/TrackedMedia'
import Login from '@/pages/Login'
import Register from '@/pages/Register'

function AppWithAuth() {
  const { user, isLoading, token } = useAuth()

  if (isLoading) {
    return (
      <div className="fixed inset-0 bg-midnight-900 flex items-center justify-center z-60">
        <div className="flex flex-col items-center justify-center gap-4">
          <div className="w-16 h-16 rounded-xl bg-gradient-to-br from-accent-500 to-blue-600 flex items-center justify-center">
            <span className="text-white text-xl font-bold">F</span>
          </div>
          <h1 className="text-title-2 font-display font-bold tracking-tight">FLIXRIUM</h1>
          <p className="text-label-2">Loading...</p>
        </div>
      </div>
    )
  }

  if (!token) {
    return <Navigate to="/login" replace />
  }

  return (
    <div className="min-h-screen bg-midnight-900 text-white">
      {/* Desktop layout */}
      <div className="hidden md:flex">
        <Sidebar />
        <div className="ml-24 md:ml-64">
          <main className="min-h-screen pb-24">
            <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/movies" element={<Movies />} />
              <Route path="/tv-shows" element={<TVShows />} />
              <Route path="/discover" element={<Discover />} />
              <Route path="/search" element={<Search />} />
              <Route path="/downloads" element={<Downloads />} />
              <Route path="/activity" element={<Activity />} />
              <Route path="/watchlist" element={<Watchlist />} />
              <Route path="/settings" element={<Settings />} />
              <Route path="/movies/:id" element={<MovieDetail />} />
              <Route path="/tv-shows/:id" element={<TVShowDetail />} />
              <Route path="/watch/:id" element={<Watch />} />
              <Route path="/tracked-media" element={<TrackedMedia />} />
            </Routes>
          </main>
        </div>
      </div>

      {/* Mobile layout */}
      <div className="md:hidden flex flex-col h-screen">
        <main className="flex-1 overflow-y-auto pb-20">
          <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/movies" element={<Movies />} />
            <Route path="/tv-shows" element={<TVShows />} />
            <Route path="/discover" element={<Discover />} />
            <Route path="/search" element={<Search />} />
            <Route path="/downloads" element={<Downloads />} />
            <Route path="/activity" element={<Activity />} />
            <Route path="/watchlist" element={<Watchlist />} />
            <Route path="/settings" element={<Settings />} />
            <Route path="/movies/:id" element={<MovieDetail />} />
            <Route path="/tv-shows/:id" element={<TVShowDetail />} />
            <Route path="/watch/:id" element={<Watch />} />
            <Route path="/tracked-media" element={<TrackedMedia />} />
          </Routes>
        </main>
        <MobileTabBar />
      </div>
    </div>
  )
}

export default function App() {
  return (
    <AuthProvider>
      <BrowserRouter>
        <AppWithAuth />
      </BrowserRouter>
    </AuthProvider>
  )
}