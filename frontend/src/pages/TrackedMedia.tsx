// FLIXRIUM Tracked Media Page - Monitor items for torrent availability
import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { trackedMediaAPI } from '@/services/api'
import { torrentAPI } from '@/services/api'
import { Magnet, Download, Clock, AlertTriangle, Trash2, PlayCircle } from 'lucide-react'

interface TrackedItem {
  id: number
  title: string
  media_type: string
  quality: string
  status: string
  magnet_uri: string | null
  torrent_url: string | null
  download_id: number | null
  last_checked: string | null
  created_at: string
}

const STATUS_COLORS: Record<string, string> = {
  tracking: 'bg-amber-500/20 text-amber-400 border-amber-500/30',
  found: 'bg-blue-500/20 text-blue-400 border-blue-500/30',
  downloading: 'bg-accent-500/20 text-accent-400 border-accent-500/30',
  completed: 'bg-green-500/20 text-green-400 border-green-500/30',
  not_found: 'bg-red-500/20 text-red-400 border-red-500/30',
}

export default function TrackedMedia() {
  const [items, setItems] = useState<TrackedItem[]>([])
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    loadItems()
  }, [])

  const loadItems = async () => {
    try {
      const res = await trackedMediaAPI.getTrackedMedia({ limit: 100 })
      setItems(res.data)
    } catch (error) {
      console.error('Failed to load tracked media', error)
    } finally {
      setLoading(false)
    }
  }

  const handleFindTorrent = async (item: TrackedItem) => {
    try {
      if (item.magnet_uri) {
        // Start download via torrent client
        await torrentAPI.addTorrent({
          magnet_uri: item.magnet_uri,
          title: item.title,
          media_type: item.media_type,
          quality: item.quality,
        })
      } else {
        alert(
          `No torrent source available for "${item.title}". Add a torrent client in Settings to download.`
        )
      }
    } catch (error: any) {
      alert(`Failed to start download: ${error.response?.data?.detail || error.message}`)
    }
  }

  const handleRemove = async (id: number) => {
    if (!window.confirm('Remove this item from tracking?')) return
    try {
      await trackedMediaAPI.deleteTrackedMedia(id)
      setItems(items.filter((i) => i.id !== id))
    } catch (error) {
      console.error('Failed to remove tracked item', error)
    }
  }

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center py-20">
        <p className="text-label-2">Loading tracked media...</p>
      </div>
    )
  }

  if (items.length === 0) {
    return (
      <div className="min-h-screen pb-24">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-20">
          <div className="text-center">
            <div className="w-20 h-20 bg-white/5 rounded-2xl flex items-center justify-center mx-auto mb-6">
              <Magnet className="w-10 h-10 text-accent-400" />
            </div>
            <h1 className="text-3xl font-display font-bold tracking-tight text-white mb-4">
              Nothing Being Tracked
            </h1>
            <p className="text-label-3 max-w-sm mx-auto mb-8">
              Add movies or TV shows from the library to track them for torrent availability.
            </p>
            <div className="flex flex-col sm:flex-row gap-3 justify-center">
              <button
                onClick={() => navigate('/movies')}
                className="px-6 py-3 bg-accent-600 hover:bg-accent-700 text-white rounded-xl text-sm font-medium transition-colors"
              >
                Browse Movies
              </button>
              <button
                onClick={() => navigate('/tv-shows')}
                className="px-6 py-3 bg-white/10 border border-white/10 hover:bg-white/20 text-white rounded-xl text-sm font-medium transition-colors"
              >
                Browse TV Shows
              </button>
            </div>
          </div>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-display font-bold tracking-tight text-white">
              Tracked Media
            </h1>
            <p className="text-label-3">
              Monitor {items.length} item(s) for torrent availability
            </p>
          </div>
        </div>

        <div className="overflow-hidden rounded-2xl border border-white/10 bg-white/5">
          <table className="w-full text-left">
            <thead>
              <tr className="border-b border-white/10 bg-white/5">
                <th className="px-6 py-4 text-[11px] font-semibold text-label-2 uppercase tracking-wider">
                  Title
                </th>
                <th className="px-6 py-4 text-[11px] font-semibold text-label-2 uppercase tracking-wider">
                  Type
                </th>
                <th className="px-6 py-4 text-[11px] font-semibold text-label-2 uppercase tracking-wider">
                  Quality
                </th>
                <th className="px-6 py-4 text-[11px] font-semibold text-label-2 uppercase tracking-wider">
                  Status
                </th>
                <th className="px-6 py-4 text-[11px] font-semibold text-label-2 uppercase tracking-wider">
                  Action
                </th>
                <th className="px-6 py-4 text-[11px] font-semibold text-label-2 uppercase tracking-wider">
                  Added
                </th>
              </tr>
            </thead>
            <tbody className="divide-y divide-white/5">
              {items.map((item) => (
                <tr
                  key={item.id}
                  className="hover:bg-white/5 transition-colors group"
                >
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-3">
                      <div className="w-10 h-10 rounded-xl bg-white/10 flex items-center justify-center overflow-hidden">
                        {item.media_type === 'movie' ? (
                          <PlayCircle className="w-5 h-5 text-accent-400" />
                        ) : (
                          <PlayCircle className="w-5 h-5 text-accent-400" />
                        )}
                      </div>
                      <div>
                        <h3 className="text-sm font-medium text-white">{item.title}</h3>
                        <p className="text-[11px] text-label-3">
                          {item.media_type === 'movie' ? 'Movie' : 'TV Show'}
                        </p>
                      </div>
                    </div>
                  </td>
                  <td className="px-6 py-4">
                    <span className="text-[11px] font-medium text-label-2 capitalize">
                      {item.media_type}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <span className="text-[11px] font-medium text-white">{item.quality}</span>
                  </td>
                  <td className="px-6 py-4">
                    <span
                      className={`px-2.5 py-0.5 rounded-full text-[10px] font-semibold border ${
                        STATUS_COLORS[item.status] || 'bg-white/10 text-label-2 border-white/10'
                      }`}
                    >
                      {item.status}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-2">
                      {item.status === 'found' && item.magnet_uri && (
                        <button
                          onClick={() => handleFindTorrent(item)}
                          className="flex items-center gap-1.5 px-3 py-1.5 bg-accent-600 hover:bg-accent-700 text-white rounded-lg text-xs font-medium transition-colors"
                        >
                          <Download className="w-3.5 h-3.5" />
                          Download
                        </button>
                      )}
                      {item.status !== 'found' && item.status !== 'completed' && (
                        <button
                          onClick={() => handleFindTorrent(item)}
                          className="flex items-center gap-1.5 px-3 py-1.5 bg-white/10 hover:bg-white/20 text-label-2 rounded-lg text-xs font-medium transition-colors border border-white/10"
                        >
                          <Magnet className="w-3.5 h-3.5" />
                          Find Torrent
                        </button>
                      )}
                      <button
                        onClick={() => handleRemove(item.id)}
                        className="p-1.5 text-label-3 hover:text-red-400 transition-colors"
                      >
                        <Trash2 className="w-3.5 h-3.5" />
                      </button>
                    </div>
                  </td>
                  <td className="px-6 py-4">
                    <span className="text-[11px] text-label-3">
                      {new Date(item.created_at).toLocaleDateString()}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <div className="mt-6 p-6 bg-amber-500/10 border border-amber-500/20 rounded-xl">
          <div className="flex items-start gap-3">
            <AlertTriangle className="w-5 h-5 text-amber-400 mt-0.5 flex-shrink-0" />
            <div>
              <h3 className="text-sm font-semibold text-white mb-1">How Tracking Works</h3>
              <p className="text-xs text-amber-300 leading-relaxed">
                1. Add movies or TV shows from the library to track them.<br />
                2. FLIXRIUM monitors for available torrents matching your quality preference.<br />
                3. When a torrent is found, click "Download" to send it to your configured torrent client.<br />
                <strong className="text-white">Note:</strong> You must configure a torrent client (qBittorrent or Transmission) in Settings before downloading.
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}