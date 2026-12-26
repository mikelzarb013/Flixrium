/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // FLIXRIUM cinematic palette
        midnight: {
          900: '#0a0a12',
          800: '#121220',
          700: '#1a1a2e',
          600: '#23233e',
        },
        accent: {
          500: '#007AFF',  // Electric blue
          400: '#0091ff',
          600: '#005bb5',
        },
        // Semantic colors for dark mode
        surface: {
          elevated: 'rgba(26, 26, 46, 0.8)',
          glass: 'rgba(26, 26, 46, 0.6)',
        },
        // UI label colors for dark mode
        label: {
          2: 'rgba(255, 255, 255, 0.6)',
          3: 'rgba(255, 255, 255, 0.4)',
        },
      },
      fontFamily: {
        sans: [
          '-apple-system',
          'BlinkMacSystemFont',
          '"SF Pro Text"',
          '"Segoe UI"',
          'Roboto',
          '"Helvetica Neue"',
          'Arial',
          'sans-serif',
        ],
        display: [
          '"SF Pro Display"',
          '-apple-system',
          'BlinkMacSystemFont',
          'sans-serif',
        ],
      },
      fontSize: {
        // Apple type scale (px → rem at 16px root)
        'large-title': ['2.125rem', { lineHeight: '2.5625rem', letterSpacing: '-0.02em' }],
        'title-1': ['1.75rem', { lineHeight: '2.125rem', letterSpacing: '-0.02em' }],
        'title-2': ['1.375rem', { lineHeight: '1.75rem', letterSpacing: '-0.015em' }],
        'title-3': ['1.25rem', { lineHeight: '1.5625rem', letterSpacing: '-0.01em' }],
        'headline': ['1.0625rem', { lineHeight: '1.375rem', fontWeight: '600' }],
        'body': ['1.0625rem', { lineHeight: '1.375rem' }],
        'callout': ['1rem', { lineHeight: '1.3125rem' }],
        'subhead': ['0.9375rem', { lineHeight: '1.25rem' }],
        'footnote': ['0.8125rem', { lineHeight: '1.125rem' }],
        'caption-1': ['0.75rem', { lineHeight: '1rem', letterSpacing: '0.01em' }],
        'caption-2': ['0.6875rem', { lineHeight: '0.8125rem', letterSpacing: '0.02em' }],
      },
      spacing: {
        4: '4px',
        8: '8px',
        12: '12px',
        16: '16px',
        20: '20px',
        24: '24px',
        32: '32px',
      },
      borderRadius: {
        'sm': '10px',
        'md': '14px',
        'lg': '22px',
        'full': '9999px',
      },
      animation: {
        'fade-in': 'fadeIn 0.3s cubic-bezier(0.32, 0.72, 0, 1)',
        'slide-up': 'slideUp 0.4s cubic-bezier(0.32, 0.72, 0, 1)',
        'scale-in': 'scaleIn 0.2s cubic-bezier(0.32, 0.72, 0, 1)',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { opacity: '0', transform: 'translateY(20px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        },
        scaleIn: {
          '0%': { opacity: '0', transform: 'scale(0.97)' },
          '100%': { opacity: '1', transform: 'scale(1)' },
        },
      },
      backdropBlur: {
        xs: '2px',
      },
    },
  },
  darkMode: 'class',
  plugins: [],
}