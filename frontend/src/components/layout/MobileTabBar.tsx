// FLIXRIUM Mobile Bottom Tab Bar
import { useLocation } from 'react-router-dom'
import { Link } from 'react-router-dom'
import { Home, Film, Tv, Compass, Search, Star, Download } from 'lucide-react'

const TabItem = ({
  icon: Icon,
  label,
  active,
  href,
}: {
  icon: React.FC<{ className?: string }>
  label: string
  active: boolean
  href: string
}) => (
  <Link
    to={href}
    className={`flex flex-col items-center justify-center gap-1 px-3 py-2 rounded-xl transition-colors ${
      active
        ? 'bg-accent-500/20 text-accent-400 border border-accent-500/30'
        : 'text-label-3 hover:text-label-1'
    }`}
  >
    <Icon className="w-5 h-5" />
    <span className="text-[10px] font-medium">{label}</span>
  </Link>
)

export function MobileTabBar() {
  const location = useLocation()
  const isActive = (path: string) => location.pathname === path

  return (
    <nav
      className="fixed bottom-4 left-4 right-4 h-12 bg-midnight-800/80 backdrop-blur-2xl border border-white/10 rounded-full px-1 z-50"
    >
      <div className="flex items-center justify-between h-full">
        <TabItem icon={Home} label="Home" active={isActive('/')} href="/" />
        <TabItem icon={Film} label="Movies" active={isActive('/movies')} href="/movies" />
        <TabItem icon={Tv} label="TV" active={isActive('/tv-shows')} href="/tv-shows" />
        <TabItem icon={Compass} label="Discover" active={isActive('/discover')} href="/discover" />
        <TabItem icon={Search} label="Search" active={isActive('/search')} href="/search" />
      </div>
    </nav>
  )
}