// FLIXRIUM Downloads Page
import { useState, useEffect } from 'react'
import { downloadAPI } from '@/services/api'
import { Download } from '@/types'
import { Download, Download as DownloadIcon, Clock, AlertCircle, CheckCircle2 } from 'lucide-react'

const STATUS_COLORS: Record<string, string> = {
  pending: 'bg-yellow-500/20 text-yellow-400 border-yellow-500/30',
  downloading: 'bg-accent-500/20 text-accent-400 border-accent-500/30',
  completed: 'bg-green-500/20 text-green-400 border-green-500/30',
  failed: 'bg-red-500/20 text-red-400 border-red-500/30',
  paused: 'bg-gray-500/20 text-gray-400 border-gray-500/30',
}

export default function Downloads() {
  const [downloads, setDownloads] = useState<Download[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadDownloads()
  }, [])

  const loadDownloads = async () => {
    try {
      const res = await downloadAPI.getDownloads({ limit: 50 })
      setDownloads(res.data)
    } catch (error) {
      console.error('Failed to load downloads', error)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center gap-4 mb-8">
          <h1 className="text-3xl font-display font-bold tracking-tight">Downloads</h1>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-6 mb-10">
          {[1, 2, 3, 4].map((i) => (
            <div key={i} className="glass-card p-6">
              <p className="text-caption-1 text-label-3 mb-1">Total Downloads</p>
              <p className="text-title-2 font-bold text-white">{downloads.length}</p>
            </div>
          ))}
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
            <p className="text-label-3 max-w-sm">Start downloading movies and TV shows to manage them here.</p>
          </div>
        ) : (
          <div className="space-y-3">
            {downloads.map((download) => (
              <div key={download.id} className="glass-card p-5 flex flex-col md:flex-row gap-4 items-start md:items-center justify-between">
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
                    {download.media_type} • {download.quality} • {Math.round((download.downloaded_bytes / (1024 * 1024 * 1024)) * 10) / 10} GB
                  </p>
                </div>
                <div className="flex flex-col md:flex-row gap-4 w-full md:w-auto">
                  <div className="flex-1">
                    <div className="flex justify-between mb-1">
                      <span className="text-[11px] text-label-3">Progress</span>
                      <span className="text-[11px] font-medium text-accent-400">{download.progress.toFixed(0)}%</span>
                    </div>
                    <div className="w-full bg-white/10 h-2 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-accent-500 rounded-full transition-all duration-500"
                        style={{ width: `${download.progress}%` }}
                      />
                    </div>
                  </div>
                  <div className="flex gap-2">
                    <button className="px-4 py-2 bg-white/10 border border-white/10 rounded-xl text-sm text-label-2 hover:bg-white/20 hover:text-white">
                      {download.status === 'completed' ? 'Play' : 'Manage'}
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