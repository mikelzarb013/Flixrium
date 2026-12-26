// FLIXRIUM Downloads Page
import { useState, useEffect } from 'react'
import { downloadAPI } from '@/services/api'
import { torrentAPI } from '@/services/api'
import { Download } from '@/types'
import {
  Download as DownloadIcon,
  Clock,
  AlertCircle,
  CheckCircle2,
  Magnet,
  Link,
  Plus,
  RefreshCw,
  Settings as SettingsIcon,
  X,
} from 'lucide-react'

const STATUS_COLORS: Record<string, string> = {
  pending: 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30',
  downloading: 'bg-accent-500/20 text-accent-400 border-accent-500/30',
  completed: 'bg-green-500/20 text-green-400 border-green-500/30',
  failed: 'bg-red-500/20 text-red-400 border-red-500/30',
  paused: 'bg-gray-500/20 text-gray-400 border-gray-500/30',
}

export default function Downloads() {
  const [downloads, setDownloads] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [clientConfigured, setClientConfigured] = useState(false)
  const [addingTorrent, setAddingTorrent] = useState(false)
  const [torrentInput, setTorrentInput] = useState('')
  const [torrentTitle, setTorrentTitle] = useState('')
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    loadDownloads()
    checkClient()
  }, [])

  const checkClient = async () => {
    try {
      const res = await torrentAPI.testConnection()
      setClientConfigured(res.data.configured)
    } catch (e) {
      setClientConfigured(false)
    }
  }

  const loadDownloads = async () => {
    try {
      const res = await torrentAPI.listDownloads({ limit: 50 })
      setDownloads(res.data)
    } catch (error) {
      console.error('Failed to load downloads', error)
    } finally {
      setLoading(false)
    }
  }

  const handleAddTorrent = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!torrentInput.trim()) return

    setAddingTorrent(true)
    setError(null)
    try {
      const isMagnet = torrentInput.startsWith('magnet:')
      const data: any = {}
      if (isMagnet) {
        data.magnet_uri = torrentInput
      } else {
        data.torrent_url = torrentInput
      }
      if (torrentTitle.trim()) data.title = torrentTitle

      await torrentAPI.addTorrent(data)
      setTorrentInput('')
      setTorrentTitle('')
      await loadDownloads()
      await checkClient()
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Failed to add torrent')
    } finally {
      setAddingTorrent(false)
    }
  }

  const handleRemove = async (id: number) => {
    if (!window.confirm('Remove this download?')) return
    try {
      await torrentAPI.removeDownload(id)
      await loadDownloads()
    } catch (e) {
      setError('Failed to remove download')
    }
  }

  const handleSync = async () => {
    try {
      await torrentAPI.syncTorrents()
      await loadDownloads()
    } catch (e) {
      setError('Sync failed')
    }
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
          <div>
            <h1 className="text-3xl font-display font-bold tracking-tight">Downloads</h1>
            <p className="text-label-3">Manage your torrent downloads</p>
          </div>

          {!clientConfigured ? (
            <div className="flex items-center gap-3 px-4 py-2 bg-amber-500/10 border border-amber-500/20 rounded-xl text-amber-300 text-sm">
              <AlertCircle className="w-4 h-4 mr-2" />
              Torrent client not configured
            </div>
          ) : null}
        </div>

        {/* Add Torrent Section */}
        {!clientConfigured ? (
          <div className="glass-card p-8 mb-8 text-center">
            <div className="flex flex-col items-center gap-4">
              <Magnet className="w-12 h-16 text-label-3" />
              <h3 className="text-headline font-semibold text-white">Configure a Torrent Client</h3>
              <p className="text-label-3 max-w-md">
                FLIXRIUM integrates with your own torrent client. Go to Settings to connect
                qBittorrent or Transmission, then add magnet links or torrent URLs here.
              </p>
              <button
                onClick={() => window.location.href = '/settings#downloads'}
                className="px-6 py-2.5 bg-accent-600 hover:bg-accent-700 text-white rounded-xl text-sm font-medium transition-colors"
              >
                Go to Settings
              </button>
            </div>
          </div>
        ) : (
          <form onSubmit={handleAddTorrent} className="glass-card p-6 mb-8">
            <div className="flex flex-col lg:flex-row gap-4">
              <div className="flex-1">
                <label className="block text-[11px] text-label-3 uppercase tracking-wider mb-2">
                  Magnet Link or Torrent URL
                </label>
                <input
                  type="text"
                  className="w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl text-white placeholder-label-3 focus:border-accent-500 focus:outline-none transition-colors"
                  placeholder="magnet:?xt=urn:btih:..."
                  value={torrentInput}
                  onChange={(e) => setTorrentInput(e.target.value)}
                />
              </div>
              <div className="flex-1">
                <label className="block text-[11px] text-label-3 uppercase tracking-wider mb-2">
                  Title (optional)
                </label>
                <input
                  type="text"
                  className="w-full px-4 py-3 bg-white/5 border border-white/10 rounded-xl text-white placeholder-label-3 focus:border-accent-500 focus:outline-none transition-colors"
                  placeholder="Movie title"
                  value={torrentTitle}
                  onChange={(e) => setTorrentTitle(e.target.value)}
                />
              </div>
              <button
                type="submit"
                disabled={addingTorrent}
                className="px-6 py-3 bg-accent-600 hover:bg-accent-700 disabled:bg-accent-600/50 text-white rounded-xl text-sm font-medium transition-colors flex items-center gap-2"
              >
                {addingTorrent ? (
                  <>
                    <RefreshCw className="w-4 h-4 animate-spin" />
                    Adding...
                  </>
                ) : (
                  <>
                    <Plus className="w-4 h-4" />
                    Add Torrent
                  </>
                )}
              </button>
            </div>
            {error && (
              <div className="mt-4 p-3 bg-red-500/10 border border-red-500/20 rounded-xl text-red-400 text-sm">
                {error}
              </div>
            )}
          </form>
        )}

        {/* Quick Stats */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-6 mb-10">
          <div className="glass-card p-6">
            <p className="text-caption-1 text-label-3 mb-1">Total</p>
            <p className="text-title-2 font-bold text-white">{downloads.length}</p>
          </div>
          <div className="glass-card p-6">
            <p className="text-caption-1 text-label-3 mb-1">Downloading</p>
            <p className="text-title-2 font-bold text-accent-400">
              {downloads.filter((d) => d.status === 'downloading').length}
            </p>
          </div>
          <div className="glass-card p-6">
            <p className="text-caption-1 text-label-3 mb-1">Completed</p>
            <p className="text-title-2 font-bold text-green-400">
              {downloads.filter((d) => d.status === 'completed').length}
            </p>
          </div>
          <div className="glass-card p-6">
            <p className="text-caption-1 text-label-3 mb-1">Total Size</p>
            <p className="text-title-2 font-bold text-white">
              {(
                downloads.reduce(
                  (sum, d) => sum + (d.size_bytes || 0),
                  0
                ) /
                (1024 * 1024 * 1024)
              ).toFixed(1)} GB
            </p>
          </div>
        </div>

        {loading ? (
          <div className="flex flex-col items-center justify-center py-20">
            <p className="text-label-2">Loading downloads...</p>
          </div>
        ) : downloads.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-20 text-center">
            <div className="w-16 h-16 bg-white/10 rounded-full flex items-center justify-center mb-4">
              <DownloadIcon className="w-8 h-8 text-label-3" />
            </div>
            <h3 className="text-headline font-semibold text-white mb-2">No downloads yet</h3>
            <p className="text-label-3 max-w-sm">
              Add a magnet link or torrent URL to start downloading.
            </p>
          </div>
        ) : (
          <div className="space-y-3">
            {downloads.map((download) => (
              <div
                key={download.id}
                className="glass-card p-5 flex flex-col md:flex-row gap-4 items-start md:items-center justify-between"
              >
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-3 mb-2">
                    <h3 className="text-sm font-semibold text-white truncate">{download.title}</h3>
                    <span
                      className={`px-2.5 py-0.5 rounded-full text-[10px] font-semibold border ${STATUS_COLORS[download.status] || STATUS_COLORS.pending}`}
                    >
                      {download.status}
                    </span>
                  </div>
                  <p className="text-[11px] text-label-3">
                    {download.media_type} • {download.quality} •{' '}
                    {Math.round((download.downloaded_bytes || 0) / (1024 * 1024 * 1024) * 10) / 10} GB
                  </p>
                </div>
                <div className="flex flex-col md:flex-row gap-4 w-full md:w-auto">
                  <div className="flex-1">
                    <div className="flex justify-between mb-1">
                      <span className="text-[11px] text-label-3">Progress</span>
                      <span className="text-[11px] font-medium text-accent-400">
                        {download.progress.toFixed(0)}%
                      </span>
                    </div>
                    <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-accent-500 rounded-full transition-all duration-500"
                        style={{ width: `${download.progress}%` }}
                      />
                    </div>
                  </div>
                  <div className="flex gap-2">
                    <button
                      onClick={() => handleRemove(download.id)}
                      className="px-4 py-2 bg-white/10 border border-white/10 rounded-xl text-sm text-label-2 hover:bg-white/20 hover:text-white"
                    >
                      <X className="w-3 h-3 mr-1" /> Remove
                    </button>
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}