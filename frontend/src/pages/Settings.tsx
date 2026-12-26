// FLIXRIUM Settings Page
import { useState } from 'react'
import { useAuth } from '@/context/AuthContext'
import { UserSettings } from '@/types'
import { torrentAPI } from '@/services/api'
import { Cog, Globe, Bell, Play, User as UserIcon, Download as DownloadIcon, AlertCircle, CheckCircle2, X, Magnet } from 'lucide-react'

export default function Settings() {
  const { settings, updateSettings, user, profiles } = useAuth()
  const [editing, setEditing] = useState(false)
  const [torrentTestStatus, setTorrentTestStatus] = useState<{
    connected: boolean
    client?: string
    torrent_count?: number
    message?: string
    error?: string
  } | null>(null)

  if (!settings || !user) {
    return (
      <div className="min-h-screen flex items-center justify-center py-20">
        <p className="text-label-2">Loading settings...</p>
      </div>
    )
  }

  const handleSave = async (e: React.FormEvent) => {
    e.preventDefault()
    setEditing(false)
    try {
      await updateSettings({
        theme: (document.getElementById('theme-select') as HTMLSelectElement)?.value || settings.theme,
        language: (document.getElementById('language-select') as HTMLSelectElement)?.value || settings.language,
        auto_play_next: (document.getElementById('auto-play') as HTMLInputElement)?.checked || settings.auto_play_next,
        skip_intro: (document.getElementById('skip-intro') as HTMLInputElement)?.checked || settings.skip_intro,
        playback_quality: (document.getElementById('quality-select') as HTMLSelectElement)?.value || settings.playback_quality,
        subtitle_language: (document.getElementById('subtitle-lang') as HTMLSelectElement)?.value || settings.subtitle_language,
        audio_language: (document.getElementById('audio-lang') as HTMLSelectElement)?.value || settings.audio_language,
        notifications_enabled: (document.getElementById('notifications') as HTMLInputElement)?.checked || settings.notifications_enabled,
        download_location: (document.getElementById('download-loc') as HTMLInputElement)?.value || settings.download_location,
        max_concurrent_downloads: parseInt((document.getElementById('max-downloads') as HTMLInputElement)?.value || String(settings.max_concurrent_downloads)),
      })
    } catch (error) {
      console.error('Failed to update settings', error)
    }
  }

  const handleSaveTorrentClient = async () => {
    const clientType = (document.getElementById('torrent-client-type') as HTMLSelectElement)?.value
    const host = (document.getElementById('torrent-host') as HTMLInputElement)?.value
    const port = parseInt((document.getElementById('torrent-port') as HTMLInputElement)?.value || '8080')
    const username = (document.getElementById('torrent-username') as HTMLInputElement)?.value || undefined
    const password = (document.getElementById('torrent-password') as HTMLInputElement)?.value || undefined
    const basePath = (document.getElementById('torrent-base-path') as HTMLInputElement)?.value || undefined

    try {
      await torrentAPI.createClient({
        client_type: clientType,
        host,
        port,
        username,
        password,
        base_path: basePath,
      })
      setTorrentTestStatus(null)
    } catch (error: any) {
      setTorrentTestStatus({
        connected: false,
        error: error.response?.data?.detail || 'Failed to save torrent client',
      })
    }
  }

  const handleTestTorrentConnection = async () => {
    setTorrentTestStatus(null)
    try {
      const res = await torrentAPI.testConnection()
      setTorrentTestStatus(res.data)
    } catch (error: any) {
      setTorrentTestStatus({
        connected: false,
        error: error.response?.data?.detail || 'Connection test failed',
      })
    }
  }

  return (
    <div className="min-h-screen pb-24">
      {/* Mobile header */}
      <div className="md:hidden">
        <div className="flex items-center justify-between px-4 py-6 border-b border-white/10 bg-midnight-800/50 backdrop-blur-md sticky top-0 z-40">
          <h1 className="text-xl font-display font-bold tracking-tight">Settings</h1>
        </div>
      </div>

      <div className="max-w-2xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center gap-4 mb-10">
          <div className="w-10 h-10 rounded-xl bg-white/10 flex items-center justify-center">
            <Cog className="w-5 h-5 text-label-2" />
          </div>
          <h1 className="text-3xl font-display font-bold tracking-tight">Settings</h1>
        </div>

        <form onSubmit={handleSave} className="space-y-10">
          {/* Profile Section */}
          <section className="glass-card p-8">
            <div className="flex items-center gap-4 mb-8">
              <UserIcon className="w-5 h-5 text-accent-400" />
              <h2 className="text-headline font-semibold text-white">Account</h2>
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Email</label>
                <p className="text-sm text-white">{user.email}</p>
              </div>
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Username</label>
                <p className="text-sm text-white">{user.username}</p>
              </div>
            </div>
            <div className="mt-6 flex gap-3">
              <button
                type="button"
                onClick={() => setEditing(true)}
                className="btn-secondary flex-1"
              >
                Edit Profile
              </button>
              <button
                type="button"
                className="btn-ghost flex-1"
              >
                Change Password
              </button>
            </div>
          </section>

          {/* Preferences Section */}
          <section className="glass-card p-8">
            <div className="flex items-center gap-4 mb-8">
              <Play className="w-5 h-5 text-accent-400" />
              <h2 className="text-headline font-semibold text-white">Playback</h2>
            </div>
            <div className="space-y-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-white">Auto-play next episode</p>
                  <p className="text-[11px] text-label-3">Automatically start the next episode</p>
                </div>
                <input
                  id="auto-play"
                  type="checkbox"
                  checked={settings.auto_play_next}
                  className="rounded bg-white/10 border-white/20 focus:ring-accent-500"
                />
              </div>
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-white">Skip intro</p>
                  <p className="text-[11px] text-label-3">Skip intro sequences when available</p>
                </div>
                <input
                  id="skip-intro"
                  type="checkbox"
                  checked={settings.skip_intro}
                  className="rounded bg-white/10 border-white/20 focus:ring-accent-500"
                />
              </div>
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Playback quality</label>
                <select
                  id="quality-select"
                  className="input-field"
                  defaultValue={settings.playback_quality}
                >
                  <option value="auto">Auto</option>
                  <option value="1080p">1080p</option>
                  <option value="720p">720p</option>
                  <option value="480p">480p</option>
                </select>
              </div>
            </div>
          </section>

          {/* Subtitles & Audio Section */}
          <section className="glass-card p-8">
            <div className="flex items-center gap-4 mb-8">
              <Globe className="w-5 h-5 text-accent-400" />
              <h2 className="text-headline font-semibold text-white">Subtitles & Audio</h2>
            </div>
            <div className="space-y-6">
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Subtitle language</label>
                <select
                  id="subtitle-lang"
                  className="input-field"
                  defaultValue={settings.subtitle_language}
                >
                  <option value="en">English</option>
                  <option value="es">Spanish</option>
                  <option value="fr">French</option>
                  <option value="de">German</option>
                  <option value="ja">Japanese</option>
                  <option value="ko">Korean</option>
                </select>
              </div>
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Audio language</label>
                <select
                  id="audio-lang"
                  className="input-field"
                  defaultValue={settings.audio_language}
                >
                  <option value="original">Original</option>
                  <option value="en">English</option>
                  <option value="es">Spanish</option>
                  <option value="fr">French</option>
                </select>
              </div>
            </div>
          </section>

          {/* Notifications Section */}
          <section className="glass-card p-8">
            <div className="flex items-center gap-4 mb-8">
              <Bell className="w-5 h-5 text-accent-400" />
              <h2 className="text-headline font-semibold text-white">Notifications</h2>
            </div>
            <div className="space-y-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-white">Enable notifications</p>
                  <p className="text-[11px] text-label-3">Receive download and activity notifications</p>
                </div>
                <input
                  id="notifications"
                  type="checkbox"
                  checked={settings.notifications_enabled}
                  className="rounded bg-white/10 border-white/20 focus:ring-accent-500"
                />
              </div>
            </div>
          </section>

          {/* Downloads Section */}
          <section className="glass-card p-8">
            <div className="flex items-center gap-4 mb-8">
              <DownloadIcon className="w-5 h-5 text-accent-400" />
              <h2 className="text-headline font-semibold text-white">Downloads</h2>
            </div>
            <div className="space-y-6">
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Download location</label>
                <input
                  id="download-loc"
                  type="text"
                  className="input-field"
                  defaultValue={settings.download_location}
                  placeholder="./downloads"
                />
              </div>
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Max concurrent downloads</label>
                <input
                  id="max-downloads"
                  type="number"
                  className="input-field w-32"
                  defaultValue={settings.max_concurrent_downloads}
                  min="1"
                  max="10"
                />
              </div>
            </div>
          </section>

          {/* Torrent Client Configuration Section */}
          <section className="glass-card p-8">
            <div className="flex items-center gap-4 mb-8">
              <Magnet className="w-5 h-5 text-accent-400" />
              <h2 className="text-headline font-semibold text-white">Torrent Client</h2>
            </div>
            <div className="space-y-6">
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Client Type</label>
                <select
                  id="torrent-client-type"
                  className="input-field w-full"
                  defaultValue="qbittorrent"
                >
                  <option value="qbittorrent">qBittorrent</option>
                  <option value="transmission">Transmission</option>
                </select>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
                <div>
                  <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Host</label>
                  <input
                    id="torrent-host"
                    type="text"
                    className="input-field"
                    defaultValue="localhost"
                    placeholder="localhost"
                  />
                </div>
                <div>
                  <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Port</label>
                  <input
                    id="torrent-port"
                    type="number"
                    className="input-field"
                    defaultValue="8080"
                    placeholder="8080"
                  />
                </div>
              </div>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
                <div>
                  <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Username</label>
                  <input
                    id="torrent-username"
                    type="text"
                    className="input-field"
                    placeholder="admin"
                  />
                </div>
                <div>
                  <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Password</label>
                  <input
                    id="torrent-password"
                    type="password"
                    className="input-field"
                    placeholder="••••••••"
                  />
                </div>
              </div>
              <div>
                <label className="block text-[11px] uppercase tracking-wider text-label-3 mb-2 font-semibold">Base Path (optional)</label>
                <input
                  id="torrent-base-path"
                  type="text"
                  className="input-field"
                  placeholder="/api"
                />
              </div>
              <div className="flex gap-3">
                <button
                  type="button"
                  onClick={handleSaveTorrentClient}
                  className="btn-primary flex-1"
                >
                  Save Torrent Client
                </button>
                <button
                  type="button"
                  onClick={handleTestTorrentConnection}
                  className="btn-secondary flex-1"
                >
                  Test Connection
                </button>
              </div>
              {torrentTestStatus && (
                <div className={`mt-4 p-3 rounded-xl text-sm ${torrentTestStatus.connected ? 'bg-green-500/10 border border-green-500/20 text-green-400' : 'bg-red-500/10 border border-red-500/20 text-red-400'}`}>
                  {torrentTestStatus.connected ? (
                    <span>
                      <CheckCircle2 className="w-4 h-4 mr-2" /> Connected to {String(torrentTestStatus.client)} ({String(torrentTestStatus.torrent_count)} torrents)
                    </span>
                  ) : (
                    <span>
                      <AlertCircle className="w-4 h-4 mr-2" /> {String(torrentTestStatus.message ?? torrentTestStatus.error ?? 'Connection failed')}
                    </span>
                  )}
                </div>
              )}
            </div>
          </section>

          <div className="pt-8">
            <button
              type="submit"
              className="btn-primary w-auto"
            >
              Save Changes
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}