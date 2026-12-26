// FLIXRIUM Sidebar - Desktop navigation
import { useState } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import {
  Home,
  Play,
  Search,
  Download,
  Bell,
  User,
  Cog,
  Film,
  Tv,
  Compass,
  Star,
  LogOut,
  ArrowLeft,
  Magnet,
  type LucideProps,
} from 'lucide-react'
import { useAuth } from '@/context/AuthContext'

const SidebarItem = ({
  icon: Icon,
  label,
  active,
  onClick,
  href,
}: {
  icon: React.FC<LucideProps>
  label: string
  active: boolean
  onClick?: () => void
  href?: string
}) => (
  <Link
    to={href!}
    onClick={onClick}
    className={`flex items-center gap-10 px-6 py-4 rounded-xl text-sm font-medium transition-colors ${
      active
        ? 'bg-accent-500 text-white shadow-lg shadow-accent-500/30'
        : 'text-label-2 hover:bg-surface-glass hover:text-white'
    }`}
  >
    <Icon className="w-5 h-5 shrink-0" />
    <span>{label}</span>
  </Link>
)

export function Sidebar() {
  const [collapsed, setCollapsed] = useState(false)
  const location = useLocation()
  const navigate = useNavigate()
  const { logout } = useAuth()

  const isActive = (path: string) => location.pathname === path

  const navItems = [
    { icon: Home, label: 'Home', href: '/' },
    { icon: Film, label: 'Movies', href: '/movies' },
    { icon: Tv, label: 'TV Shows', href: '/tv-shows' },
    { icon: Compass, label: 'Discover', href: '/discover' },
    { icon: Search, label: 'Search', href: '/search' },
    { icon: Download, label: 'Downloads', href: '/downloads' },
    { icon: Bell, label: 'Activity', href: '/activity' },
    { icon: Star, label: 'Watchlist', href: '/watchlist' },
    { icon: Magnet, label: 'Tracked Media', href: '/tracked-media' },
    { icon: Cog, label: 'Settings', href: '/settings' },
  ]

  return (
    <aside
      className={`fixed left-0 top-0 bottom-0 w-24 md:w-64 bg-midnight-800/80 backdrop-blur-xl border-r border-white/10 z-50 transition-all duration-300 ${
        collapsed ? 'md:w-16' : ''
      }`}
    >
      <div className="flex flex-col h-full">
        <div className={`flex items-center gap-3 h-16 px-4 ${collapsed ? 'justify-center' : 'justify-start'}`}>
          <div className="w-8 h-8 rounded-lg bg-gradient-to-br from-accent-500 to-blue-600 flex items-center justify-center">
            <span className="text-white text-xs font-bold">F</span>
          </div>
          {!collapsed && (
            <span className="font-display text-xl font-bold tracking-tight">FLIXRIUM</span>
          )}
        </div>

        <nav className="flex-1 overflow-y-auto py-4 px-2">
          {navItems.map((item) => {
            const active = isActive(item.href!)
            return (
              <SidebarItem
                key={item.label}
                icon={item.icon}
                label={item.label}
                active={active || (item.label === 'Home' && location.pathname === '/')}
                href={item.href}
              />
            )
          })}
        </nav>

        <div className="p-4 border-t border-white/10">
          <button
            onClick={logout}
            className="flex w-full items-center gap-3 px-4 py-3 rounded-xl text-sm font-medium text-label-2 hover:bg-surface-glass hover:text-white transition-colors"
          >
            <LogOut className="w-4 h-4" />
            <span>Sign Out</span>
          </button>
        </div>
      </div>
    </aside>
  )
}