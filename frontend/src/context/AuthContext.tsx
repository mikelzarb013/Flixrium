// FLIXRIUM Authentication Context
import React, { createContext, useContext, useState, useEffect, ReactNode } from 'react'
import { User, Profile, UserSettings } from '@/types'
import { authAPI, userAPI } from '@/services/api'

interface AuthContextType {
  user: User | null
  profiles: Profile[]
  settings: UserSettings | null
  token: string | null
  isLoading: boolean
  login: (username: string, password: string) => Promise<void>
  register: (data: {
    email: string
    username: string
    full_name?: string
    password: string
  }) => Promise<void>
  logout: () => void
  setProfiles: (profiles: Profile[]) => void
  fetchSettings: () => Promise<void>
  updateSettings: (data: Partial<UserSettings>) => Promise<void>
}

const AuthContext = createContext<AuthContextType | undefined>(undefined)

export function AuthProvider({ children }: { children: ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [profiles, setProfiles] = useState<Profile[]>([])
  const [settings, setSettings] = useState<UserSettings | null>(null)
  const [token, setToken] = useState<string | null>(null)
  const [isLoading, setIsLoading] = useState(true)

  useEffect(() => {
    const savedToken = localStorage.getItem('flixrium_token')
    if (savedToken) {
      setToken(savedToken)
      loadUser()
    } else {
      setIsLoading(false)
    }
  }, [])

  const loadUser = async () => {
    try {
      const response = await authAPI.me()
      setUser(response.data)
      await fetchProfiles()
      await fetchSettings()
    } catch (error) {
      console.error('Failed to load user', error)
      logout()
    } finally {
      setIsLoading(false)
    }
  }

  const fetchProfiles = async () => {
    try {
      const response = await userAPI.getProfiles()
      setProfiles(response.data)
    } catch (error) {
      console.error('Failed to load profiles', error)
    }
  }

  const fetchSettings = async () => {
    try {
      const response = await userAPI.getSettings()
      setSettings(response.data)
    } catch (error) {
      console.error('Failed to load settings', error)
    }
  }

  const login = async (username: string, password: string) => {
    const response = await authAPI.login(username, password)
    const token = response.data.access_token
    localStorage.setItem('flixrium_token', token)
    setToken(token)
    setIsLoading(true)
    await loadUser()
  }

  const register = async (data: {
    email: string
    username: string
    full_name?: string
    password: string
  }) => {
    await authAPI.register(data)
  }

  const logout = () => {
    localStorage.removeItem('flixrium_token')
    setUser(null)
    setProfiles([])
    setSettings(null)
    setToken(null)
    setIsLoading(false)
  }

  const updateSettings = async (data: Partial<UserSettings>) => {
    const response = await userAPI.updateSettings(data)
    setSettings(response.data)
  }

  return (
    <AuthContext.Provider value={{
      user,
      profiles,
      settings,
      token,
      isLoading,
      login,
      register,
      logout,
      setProfiles,
      fetchSettings,
      updateSettings,
    }}>
      {children}
    </AuthContext.Provider>
  )
}

export const useAuth = () => {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}