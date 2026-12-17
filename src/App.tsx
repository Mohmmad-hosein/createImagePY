import { useState, useEffect } from 'react'

const STYLES = [
  { key: 'mandala', icon: '🔮', name: 'ماندالا', desc: 'الگوهای متقارن و زیبا' },
  { key: 'fractal', icon: '🌀', name: 'فراکتال', desc: 'مندلبرو و جولیا' },
  { key: 'wave', icon: '🌊', name: 'هنر موجی', desc: 'امواج رنگارنگ' },
  { key: 'geometric', icon: '📐', name: 'الگوی هندسی', desc: 'مثلث، دایره، لوزی' },
  { key: 'noise', icon: '✨', name: 'هنر نویزی', desc: 'بافت‌های طبیعی' },
  { key: 'particle', icon: '⭐', name: 'هنر ذره‌ای', desc: 'ذرات نورانی' },
  { key: 'flow', icon: '🎭', name: 'جریان انتزاعی', desc: 'خطوط روان' },
  { key: 'plasma', icon: '🔥', name: 'پلاسما', desc: 'افکت‌های پلاسما' },
  { key: 'voronoi', icon: '💎', name: 'ورونوی', desc: 'دیاگرام هندسی' },
]

const PALETTES: Record<string, string[]> = {
  sunset: ['#FF5E4D', '#FF9A00', '#FFCE56', '#C850B4', '#643296'],
  ocean: ['#003049', '#0077B6', '#00B4D8', '#90E0EF', '#CAF0F8'],
  forest: ['#1B4332', '#2E7D32', '#66BB6A', '#A5D6A7', '#C8E6C9'],
  fire: ['#FF0000', '#FF5722', '#FF9800', '#FFC107', '#FFEB3B'],
  galaxy: ['#0A0028', '#1E0064', '#5000B4', '#9632FF', '#C864FF'],
  neon: ['#FF00FF', '#00FFFF', '#FFFF00', '#00FF00', '#FF6400'],
  pastel: ['#FFB3BA', '#FFDFBA', '#FFFFBA', '#BAFFC9', '#BAE1FF'],
  mono: ['#000000', '#323232', '#646464', '#B4B4B4', '#FFFFFF'],
  autumn: ['#8B4513', '#CD5C00', '#DAA520', '#B8860B', '#800000'],
  ice: ['#C8E6FF', '#96C8FF', '#64AAF0', '#3278C8', '#143C96'],
  candy: ['#FF69B4', '#FFB6C1', '#B0E0E6', '#98FA98', '#FFDAB9'],
  midnight: ['#0A0A28', '#141450', '#282878', '#503CA0', '#7850C8'],
}

const COMMANDS = [
  { cmd: 'python image_generator.py mandala -s 1920x1080 -p galaxy', desc: 'تولید ماندالا با پالت کهکشانی' },
  { cmd: 'python image_generator.py fractal -s 2000x2000 -p neon --zoom 10', desc: 'فراکتال با بزرگ‌نمایی' },
  { cmd: 'python image_generator.py wave -s 1920x1080 -p ocean', desc: 'هنر موجی اقیانوسی' },
  { cmd: 'python image_generator.py flow -s 1920x1080 -p midnight --num-lines 800', desc: 'جریان انتزاعی' },
  { cmd: 'python image_generator.py geometric -s 1080x1080 -p fire --style-opt style=diamonds', desc: 'الگوی لوزی آتشین' },
  { cmd: 'python image_generator.py noise -s 1920x1080 -p forest --scale 0.02', desc: 'بافت جنگلی' },
  { cmd: 'python image_generator.py particle -s 1920x1080 -p galaxy --num-particles 8000', desc: 'ذرات کهکشانی' },
  { cmd: 'python image_generator.py voronoi -s 1080x1080 -p neon --num-points 80', desc: 'ورونوی نئونی' },
]

function App() {
  const [activeTab, setActiveTab] = useState<'overview' | 'styles' | 'commands' | 'install'>('overview')
  const [copiedCmd, setCopiedCmd] = useState<string | null>(null)
  const [selectedPalette, setSelectedPalette] = useState<string>('sunset')
  const [previewStyle, setPreviewStyle] = useState<string>('mandala')

  const copyToClipboard = (text: string) => {
    navigator.clipboard.writeText(text)
    setCopiedCmd(text)
    setTimeout(() => setCopiedCmd(null), 2000)
  }

  const downloadPython = () => {
    const link = document.createElement('a')
    link.href = '/image_generator.py'
    link.download = 'image_generator.py'
    link.click()
  }

  useEffect(() => {
    // Animate on mount
  }, [])

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-950 via-gray-900 to-gray-950 text-white" dir="rtl">
      {/* Header */}
      <header className="relative overflow-hidden border-b border-white/10">
        <div className="absolute inset-0 bg-gradient-to-r from-purple-500/10 via-pink-500/10 to-cyan-500/10" />
        <div className="absolute inset-0">
          {Array.from({ length: 20 }).map((_, i) => (
            <div
              key={i}
              className="absolute rounded-full opacity-20 animate-pulse"
              style={{
                width: `${Math.random() * 6 + 2}px`,
                height: `${Math.random() * 6 + 2}px`,
                left: `${Math.random() * 100}%`,
                top: `${Math.random() * 100}%`,
                backgroundColor: ['#FF5E4D', '#00B4D8', '#FFCE56', '#9632FF', '#00FF00'][i % 5],
                animationDelay: `${Math.random() * 3}s`,
                animationDuration: `${2 + Math.random() * 3}s`,
              }}
            />
          ))}
        </div>
        <div className="relative max-w-6xl mx-auto px-6 py-12 text-center">
          <div className="text-6xl mb-4">🎨</div>
          <h1 className="text-5xl font-black bg-gradient-to-r from-purple-400 via-pink-400 to-cyan-400 bg-clip-text text-transparent mb-3">
            ArtForge
          </h1>
          <p className="text-xl text-gray-300 mb-2">ابزار تولید تصویر حرفه‌ای با پایتون</p>
          <p className="text-sm text-gray-500">Professional Image Generator Tool — Version 2.0</p>
          <div className="mt-6 flex items-center justify-center gap-4 flex-wrap">
            <button
              onClick={downloadPython}
              className="px-8 py-3 bg-gradient-to-r from-purple-600 to-pink-600 rounded-xl font-bold text-lg hover:from-purple-500 hover:to-pink-500 transition-all duration-300 shadow-lg shadow-purple-500/25 hover:shadow-purple-500/40 hover:scale-105 active:scale-95"
            >
              ⬇️ دانلود فایل پایتون
            </button>
            <a
              href="https://pypi.org/project/Pillow/"
              target="_blank"
              rel="noopener noreferrer"
              className="px-6 py-3 bg-white/10 border border-white/20 rounded-xl font-medium hover:bg-white/20 transition-all duration-300"
            >
              📦 مستندات Pillow
            </a>
          </div>
        </div>
      </header>

      {/* Navigation */}
      <nav className="sticky top-0 z-50 bg-gray-950/80 backdrop-blur-xl border-b border-white/10">
        <div className="max-w-6xl mx-auto px-6">
          <div className="flex gap-1 overflow-x-auto py-3">
            {[
              { key: 'overview', label: '🏠 نمای کلی', },
              { key: 'styles', label: '🎨 سبک‌ها', },
              { key: 'commands', label: '💻 دستورات', },
              { key: 'install', label: '📦 نصب و راه‌اندازی', },
            ].map(tab => (
              <button
                key={tab.key}
                onClick={() => setActiveTab(tab.key as any)}
                className={`px-5 py-2.5 rounded-lg font-medium whitespace-nowrap transition-all duration-300 ${
                  activeTab === tab.key
                    ? 'bg-gradient-to-r from-purple-600 to-pink-600 text-white shadow-lg'
                    : 'text-gray-400 hover:text-white hover:bg-white/5'
                }`}
              >
                {tab.label}
              </button>
            ))}
          </div>
        </div>
      </nav>

      {/* Content */}
      <main className="max-w-6xl mx-auto px-6 py-10">
        {/* Overview Tab */}
        {activeTab === 'overview' && (
          <div className="space-y-10 animate-fadeIn">
            {/* Features */}
            <section>
              <h2 className="text-3xl font-bold mb-6 flex items-center gap-3">
                <span className="text-4xl">⚡</span> ویژگی‌ها
              </h2>
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {[
                  { icon: '🎨', title: '۹ سبک هنری', desc: 'ماندالا، فراکتال، موج، هندسی، نویز، ذره‌ای، جریان، پلاسما، ورونوی' },
                  { icon: '🌈', title: '۱۲ پالت رنگی', desc: 'غروب، اقیانوس، جنگل، آتش، کهکشان، نئون، پاستل و...' },
                  { icon: '📐', title: 'اندازه دلخواه', desc: 'تولید تصویر با هر اندازه‌ای تا 4K و بالاتر' },
                  { icon: '🎲', title: 'تکرارپذیری', desc: 'با سید تصادفی، دقیقاً همان تصویر را دوباره بسازید' },
                  { icon: '📦', title: 'تولید دسته‌ای', desc: 'تولید تعداد زیادی تصویر با یک دستور' },
                  { icon: '⚡', title: 'سریع و سبک', desc: 'فقط به Pillow نیاز دارد — بدون وابستگی سنگین' },
                ].map((feat, i) => (
                  <div
                    key={i}
                    className="p-5 bg-white/5 border border-white/10 rounded-2xl hover:bg-white/10 hover:border-white/20 transition-all duration-300 group"
                  >
                    <div className="text-3xl mb-3 group-hover:scale-110 transition-transform">{feat.icon}</div>
                    <h3 className="text-lg font-bold mb-1">{feat.title}</h3>
                    <p className="text-gray-400 text-sm">{feat.desc}</p>
                  </div>
                ))}
              </div>
            </section>

            {/* Quick Start */}
            <section>
              <h2 className="text-3xl font-bold mb-6 flex items-center gap-3">
                <span className="text-4xl">🚀</span> شروع سریع
              </h2>
              <div className="bg-gray-900/80 border border-white/10 rounded-2xl p-6 space-y-4">
                <div className="space-y-3">
                  {[
                    { step: '۱', text: 'نصب پایتون ۳.۷+', cmd: 'python --version' },
                    { step: '۲', text: 'نصب Pillow', cmd: 'pip install Pillow' },
                    { step: '۳', text: 'دانلود و اجرا', cmd: 'python image_generator.py mandala -p galaxy' },
                  ].map((s, i) => (
                    <div key={i} className="flex items-center gap-4">
                      <span className="w-8 h-8 flex items-center justify-center bg-purple-600 rounded-full text-sm font-bold shrink-0">
                        {s.step}
                      </span>
                      <div className="flex-1">
                        <p className="text-gray-300 text-sm mb-1">{s.text}</p>
                        <div className="flex items-center gap-2">
                          <code className="flex-1 bg-black/40 px-4 py-2 rounded-lg text-green-400 text-sm font-mono" dir="ltr">
                            $ {s.cmd}
                          </code>
                          <button
                            onClick={() => copyToClipboard(s.cmd)}
                            className="p-2 hover:bg-white/10 rounded-lg transition-colors"
                            title="کپی"
                          >
                            {copiedCmd === s.cmd ? '✅' : '📋'}
                          </button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </section>

            {/* Palette Preview */}
            <section>
              <h2 className="text-3xl font-bold mb-6 flex items-center gap-3">
                <span className="text-4xl">🌈</span> پیش‌نمایش پالت‌ها
              </h2>
              <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 gap-3">
                {Object.entries(PALETTES).map(([name, colors]) => (
                  <button
                    key={name}
                    onClick={() => setSelectedPalette(name)}
                    className={`p-3 rounded-xl border transition-all duration-300 ${
                      selectedPalette === name
                        ? 'border-purple-500 bg-purple-500/10 scale-105'
                        : 'border-white/10 bg-white/5 hover:bg-white/10'
                    }`}
                  >
                    <div className="flex h-8 rounded-lg overflow-hidden mb-2">
                      {colors.map((c, i) => (
                        <div key={i} className="flex-1" style={{ backgroundColor: c }} />
                      ))}
                    </div>
                    <p className="text-xs text-gray-400 text-center">{name}</p>
                  </button>
                ))}
              </div>
            </section>
          </div>
        )}

        {/* Styles Tab */}
        {activeTab === 'styles' && (
          <div className="space-y-6 animate-fadeIn">
            <h2 className="text-3xl font-bold mb-2 flex items-center gap-3">
              <span className="text-4xl">🎨</span> سبک‌های تولید تصویر
            </h2>
            <p className="text-gray-400 mb-8">هر سبک الگوریتم منحصربه‌فردی برای تولید تصاویر هنری دارد</p>

            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
              {STYLES.map((style) => (
                <div
                  key={style.key}
                  onClick={() => setPreviewStyle(style.key)}
                  className={`p-6 rounded-2xl border cursor-pointer transition-all duration-300 group ${
                    previewStyle === style.key
                      ? 'border-purple-500 bg-purple-500/10 shadow-lg shadow-purple-500/10'
                      : 'border-white/10 bg-white/5 hover:bg-white/10 hover:border-white/20'
                  }`}
                >
                  <div className="text-5xl mb-4 group-hover:scale-110 transition-transform">{style.icon}</div>
                  <h3 className="text-xl font-bold mb-1">{style.name}</h3>
                  <p className="text-gray-400 text-sm mb-4">{style.desc}</p>
                  <div className="flex items-center gap-2">
                    <code className="text-xs bg-black/40 px-3 py-1.5 rounded-lg text-green-400 font-mono" dir="ltr">
                      {style.key}
                    </code>
                    <button
                      onClick={(e) => {
                        e.stopPropagation()
                        copyToClipboard(`python image_generator.py ${style.key} -p ${selectedPalette}`)
                      }}
                      className="text-xs px-3 py-1.5 bg-white/10 rounded-lg hover:bg-white/20 transition-colors"
                    >
                      {copiedCmd === `python image_generator.py ${style.key} -p ${selectedPalette}` ? '✅ کپی شد' : '📋 کپی دستور'}
                    </button>
                  </div>
                </div>
              ))}
            </div>

            {/* Style Details */}
            <div className="mt-8 bg-gray-900/80 border border-white/10 rounded-2xl p-6">
              <h3 className="text-xl font-bold mb-4">⚙️ تنظیمات اختصاصی سبک‌ها</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
                <div className="space-y-2">
                  <h4 className="text-purple-400 font-bold">🔮 ماندالا</h4>
                  <p className="text-gray-400 font-mono text-xs" dir="ltr">--complexity 8 --layers 5</p>
                  <h4 className="text-purple-400 font-bold mt-3">🌀 فراکتال</h4>
                  <p className="text-gray-400 font-mono text-xs" dir="ltr">--zoom 1.0 --max-iter 200</p>
                  <h4 className="text-purple-400 font-bold mt-3">🌊 موج</h4>
                  <p className="text-gray-400 font-mono text-xs" dir="ltr">--waves 20</p>
                </div>
                <div className="space-y-2">
                  <h4 className="text-purple-400 font-bold">📐 هندسی</h4>
                  <p className="text-gray-400 font-mono text-xs" dir="ltr">--grid-size 15 --style-opt style=diamonds</p>
                  <h4 className="text-purple-400 font-bold mt-3">✨ نویز</h4>
                  <p className="text-gray-400 font-mono text-xs" dir="ltr">--scale 0.01 --octaves 6</p>
                  <h4 className="text-purple-400 font-bold mt-3">⭐ ذره‌ای</h4>
                  <p className="text-gray-400 font-mono text-xs" dir="ltr">--num-particles 5000</p>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Commands Tab */}
        {activeTab === 'commands' && (
          <div className="space-y-6 animate-fadeIn">
            <h2 className="text-3xl font-bold mb-2 flex items-center gap-3">
              <span className="text-4xl">💻</span> دستورات نمونه
            </h2>
            <p className="text-gray-400 mb-8">مجموعه‌ای از دستورات آماده برای تولید تصاویر زیبا</p>

            <div className="space-y-4">
              {COMMANDS.map((item, i) => (
                <div
                  key={i}
                  className="bg-gray-900/80 border border-white/10 rounded-2xl p-5 hover:border-white/20 transition-all duration-300 group"
                >
                  <p className="text-gray-300 text-sm mb-3">{item.desc}</p>
                  <div className="flex items-center gap-2">
                    <code
                      className="flex-1 bg-black/50 px-4 py-3 rounded-xl text-green-400 font-mono text-sm overflow-x-auto"
                      dir="ltr"
                    >
                      $ {item.cmd}
                    </code>
                    <button
                      onClick={() => copyToClipboard(item.cmd)}
                      className="p-3 hover:bg-white/10 rounded-xl transition-colors shrink-0"
                      title="کپی"
                    >
                      {copiedCmd === item.cmd ? '✅' : '📋'}
                    </button>
                  </div>
                </div>
              ))}
            </div>

            {/* Batch Generation */}
            <div className="mt-8 bg-gradient-to-r from-purple-500/10 to-pink-500/10 border border-purple-500/20 rounded-2xl p-6">
              <h3 className="text-xl font-bold mb-3">📦 تولید دسته‌ای</h3>
              <p className="text-gray-300 text-sm mb-4">
                با پارامتر <code className="text-purple-400 bg-black/30 px-2 py-0.5 rounded" dir="ltr">--batch</code> می‌توانید
                تعداد زیادی تصویر با سیدهای مختلف تولید کنید:
              </p>
              <div className="flex items-center gap-2">
                <code className="flex-1 bg-black/40 px-4 py-3 rounded-xl text-green-400 font-mono text-sm" dir="ltr">
                  $ python image_generator.py mandala --batch 10 --batch-dir my_art -p galaxy
                </code>
                <button
                  onClick={() => copyToClipboard('python image_generator.py mandala --batch 10 --batch-dir my_art -p galaxy')}
                  className="p-3 hover:bg-white/10 rounded-xl transition-colors shrink-0"
                >
                  {copiedCmd === 'python image_generator.py mandala --batch 10 --batch-dir my_art -p galaxy' ? '✅' : '📋'}
                </button>
              </div>
            </div>

            {/* Help Command */}
            <div className="bg-gray-900/80 border border-white/10 rounded-2xl p-6">
              <h3 className="text-xl font-bold mb-3">❓ راهنمای کامل</h3>
              <p className="text-gray-300 text-sm mb-4">برای مشاهده تمام گزینه‌ها:</p>
              <div className="flex items-center gap-2">
                <code className="flex-1 bg-black/40 px-4 py-3 rounded-xl text-green-400 font-mono text-sm" dir="ltr">
                  $ python image_generator.py --help
                </code>
                <button
                  onClick={() => copyToClipboard('python image_generator.py --help')}
                  className="p-3 hover:bg-white/10 rounded-xl transition-colors shrink-0"
                >
                  {copiedCmd === 'python image_generator.py --help' ? '✅' : '📋'}
                </button>
              </div>
            </div>
          </div>
        )}

        {/* Install Tab */}
        {activeTab === 'install' && (
          <div className="space-y-8 animate-fadeIn">
            <h2 className="text-3xl font-bold mb-2 flex items-center gap-3">
              <span className="text-4xl">📦</span> نصب و راه‌اندازی
            </h2>

            {/* Requirements */}
            <section className="bg-gray-900/80 border border-white/10 rounded-2xl p-6">
              <h3 className="text-xl font-bold mb-4">📋 پیش‌نیازها</h3>
              <div className="space-y-3">
                {[
                  { name: 'Python 3.7+', desc: 'نسخه ۳.۷ یا بالاتر پایتون', link: 'https://python.org' },
                  { name: 'Pillow', desc: 'کتابخانه پردازش تصویر پایتون', link: 'https://pypi.org/project/Pillow/' },
                ].map((req, i) => (
                  <div key={i} className="flex items-center gap-4 p-3 bg-white/5 rounded-xl">
                    <span className="w-8 h-8 flex items-center justify-center bg-green-600/20 text-green-400 rounded-full text-sm">
                      ✓
                    </span>
                    <div className="flex-1">
                      <p className="font-bold">{req.name}</p>
                      <p className="text-gray-400 text-sm">{req.desc}</p>
                    </div>
                    <a
                      href={req.link}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-purple-400 hover:text-purple-300 text-sm"
                    >
                      🔗 لینک
                    </a>
                  </div>
                ))}
              </div>
            </section>

            {/* Installation Steps */}
            <section className="bg-gray-900/80 border border-white/10 rounded-2xl p-6">
              <h3 className="text-xl font-bold mb-4">🔧 مراحل نصب</h3>
              <div className="space-y-4">
                {[
                  {
                    title: 'نصب Pillow',
                    cmds: [
                      { platform: 'ویندوز / مک / لینوکس', cmd: 'pip install Pillow' },
                      { platform: 'با pip3', cmd: 'pip3 install Pillow' },
                      { platform: 'conda', cmd: 'conda install pillow' },
                    ],
                  },
                  {
                    title: 'دانلود ابزار',
                    cmds: [
                      { platform: 'دانلود مستقیم', cmd: '# روی دکمه "دانلود فایل پایتون" بالا کلیک کنید' },
                    ],
                  },
                  {
                    title: 'اجرای اولین تصویر',
                    cmds: [
                      { platform: 'تولید ماندالا', cmd: 'python image_generator.py mandala -p galaxy' },
                      { platform: 'با اندازه دلخواه', cmd: 'python image_generator.py mandala -s 3840x2160 -p galaxy' },
                    ],
                  },
                ].map((step, i) => (
                  <div key={i} className="space-y-2">
                    <h4 className="font-bold text-purple-400 flex items-center gap-2">
                      <span className="w-6 h-6 flex items-center justify-center bg-purple-600 rounded-full text-xs">
                        {i + 1}
                      </span>
                      {step.title}
                    </h4>
                    {step.cmds.map((c, j) => (
                      <div key={j} className="flex items-center gap-2 mr-8">
                        <span className="text-gray-500 text-xs w-32 shrink-0">{c.platform}:</span>
                        <code className="flex-1 bg-black/40 px-3 py-2 rounded-lg text-green-400 font-mono text-sm" dir="ltr">
                          {c.cmd.startsWith('#') ? c.cmd : `$ ${c.cmd}`}
                        </code>
                      </div>
                    ))}
                  </div>
                ))}
              </div>
            </section>

            {/* Architecture */}
            <section className="bg-gray-900/80 border border-white/10 rounded-2xl p-6">
              <h3 className="text-xl font-bold mb-4">🏗️ ساختار کد</h3>
              <div className="bg-black/40 rounded-xl p-4 font-mono text-sm text-gray-300 overflow-x-auto" dir="ltr">
                <pre>{`image_generator.py
├── Color Palettes (12 palettes)
├── Helper Functions
│   ├── lerp_color()
│   ├── get_gradient_color()
│   ├── hsl_to_rgb()
│   ├── noise_2d()
│   ├── smooth_noise()
│   └── fbm_noise()
├── Generators
│   ├── MandalaGenerator
│   ├── FractalGenerator
│   ├── WaveArtGenerator
│   ├── GeometricPatternGenerator
│   ├── NoiseArtGenerator
│   ├── ParticleArtGenerator
│   ├── AbstractFlowGenerator
│   ├── PlasmaGenerator
│   └── VoronoiGenerator
├── Core Engine
│   ├── generate_image()
│   └── batch_generate()
└── CLI Interface
    └── main() with argparse`}</pre>
              </div>
            </section>

            {/* Tips */}
            <section className="bg-gradient-to-r from-cyan-500/10 to-blue-500/10 border border-cyan-500/20 rounded-2xl p-6">
              <h3 className="text-xl font-bold mb-4">💡 نکات و ترفندها</h3>
              <ul className="space-y-3 text-gray-300 text-sm">
                <li className="flex items-start gap-2">
                  <span className="text-cyan-400">•</span>
                  <span>برای تصاویر با کیفیت چاپ، از اندازه <code className="text-cyan-400 bg-black/30 px-1 rounded" dir="ltr">3840x2160</code> یا بالاتر استفاده کنید</span>
                </li>
                <li className="flex items-start gap-2">
                  <span className="text-cyan-400">•</span>
                  <span>با <code className="text-cyan-400 bg-black/30 px-1 rounded" dir="ltr">--seed</code> می‌توانید دقیقاً همان تصویر قبلی را دوباره بسازید</span>
                </li>
                <li className="flex items-start gap-2">
                  <span className="text-cyan-400">•</span>
                  <span>فراکتال با <code className="text-cyan-400 bg-black/30 px-1 rounded" dir="ltr">--zoom</code> بالاتر، جزئیات بیشتری نشان می‌دهد ولی کندتر است</span>
                </li>
                <li className="flex items-start gap-2">
                  <span className="text-cyan-400">•</span>
                  <span>فرمت خروجی را با پسوند فایل تعیین کنید: <code className="text-cyan-400 bg-black/30 px-1 rounded" dir="ltr">.png</code> یا <code className="text-cyan-400 bg-black/30 px-1 rounded" dir="ltr">.jpg</code></span>
                </li>
                <li className="flex items-start gap-2">
                  <span className="text-cyan-400">•</span>
                  <span>سبک <code className="text-cyan-400 bg-black/30 px-1 rounded" dir="ltr">geometric</code> از <code className="text-cyan-400 bg-black/30 px-1 rounded" dir="ltr">--style-opt</code> برای انتخاب زیرسبک استفاده می‌کند</span>
                </li>
              </ul>
            </section>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-white/10 mt-10">
        <div className="max-w-6xl mx-auto px-6 py-8 text-center">
          <p className="text-gray-500 text-sm">
            🎨 ArtForge v2.0 — ساخته شده با ❤️ و پایتون
          </p>
          <p className="text-gray-600 text-xs mt-2">
            ۹ سبک هنری • ۱۲ پالت رنگی • تولید نامحدود تصویر
          </p>
        </div>
      </footer>
    </div>
  )
}

export default App
