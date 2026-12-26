// FLIXRIUM Activity Page
import { useState, useEffect } from 'react'
import { activityAPI } from '@/services/api'
import { Activity } from '@/types'
import { Play, Download, Star, Clock } from 'lucide-react'

const ACTION_ICONS: Record<string, React.FC<{ className?: string }>> = {
  watch: Play,
  download: Download,
  add_to_watchlist: Star,
  continue_watching: Clock,
}

export default function Activity() {
  const [activities, setActivities] = useState<Activity[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadActivity()
  }, [])

  const loadActivity = async () => {
    try {
      const res = await activityAPI.getActivity({ limit: 50 })
      setActivities(res.data)
    } catch (error) {
      console.error('Failed to load activity', error)
    } finally {
      setLoading(false)
    }
  }

  const getIcon = (action: string) => {
    const Icon = ACTION_ICONS[action] || Clock
    return <Icon className="w-4 h-4" />
  }

  return (
    <div className="min-h-screen pb-24">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex items-center gap-4 mb-8">
          <h1 className="text-3xl font-display font-bold tracking-tight">Activity</h1>
        </div>

        {loading ? (
          <div className="flex flex-col items-center justify-center py-20">
            <p className="text-label-2">Loading activity...</p>
          </div>
        ) : activities.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-20 text-center">
            <div className="w-16 h-16 bg-white/10 rounded-full flex items-center justify-center mb-4">
              <Clock className="w-8 h-8 text-label-3" />
            </div>
            <h3 className="text-headline font-semibold text-white mb-2">No recent activity</h3>
            <p className="text-label-3 max-w-sm">Your viewing and download activity will appear here.</p>
          </div>
        ) : (
          <div className="space-y-4">
            {activities.map((activity) => (
              <div key={activity.id} className="glass-card p-5 flex gap-4">
                <div className="w-10 h-10 rounded-lg bg-white/10 flex items-center justify-center shrink-0">
                  {getIcon(activity.action)}
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-white">{activity.description || activity.action}</p>
                  <p className="text-[11px] text-label-3 mt-1">
                    {new Date(activity.created_at).toLocaleDateString()} {new Date(activity.created_at).toLocaleTimeString()}
                  </p>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}