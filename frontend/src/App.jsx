import { useState, useEffect } from 'react'
import { Button } from '@/components/ui/button.jsx'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card.jsx'
import { Input } from '@/components/ui/input.jsx'
import { ScrollArea } from '@/components/ui/scroll-area.jsx'
import { Brain, Send, User, Sparkles, BookOpen, Target, Heart, Zap } from 'lucide-react'
import './App.css'

function App() {
  const [messages, setMessages] = useState([])
  const [inputMessage, setInputMessage] = useState('')
  const [profile, setProfile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [isTyping, setIsTyping] = useState(false)

  const API_BASE_URL = 'http://localhost:5000/api'

  useEffect(() => {
    fetchProfile()
    
    // 초기 인사 메시지
    setMessages([{
      role: 'assistant',
      content: '안녕하세요! 저는 온톨로지 기반 지능형 디지털 분신입니다. 저의 지식 베이스를 활용하여 질문에 답변해드리겠습니다. 무엇을 도와드릴까요?'
    }])
  }, [])

  const fetchProfile = async () => {
    try {
      const response = await fetch(`${API_BASE_URL}/profile`)
      const data = await response.json()
      setProfile(data)
    } catch (error) {
      console.error('프로필 로드 실패:', error)
    }
  }

  const sendMessage = async () => {
    if (!inputMessage.trim() || loading) return

    const userMessage = inputMessage.trim()
    setInputMessage('')
    setMessages(prev => [...prev, { role: 'user', content: userMessage }])
    setLoading(true)
    setIsTyping(true)

    try {
      const response = await fetch(`${API_BASE_URL}/chat`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: userMessage })
      })

      const data = await response.json()
      
      setTimeout(() => {
        setMessages(prev => [...prev, { 
          role: 'assistant', 
          content: data.response || data.error || '응답을 받을 수 없습니다.' 
        }])
        setIsTyping(false)
      }, 500)
      
      // 프로필 새로고침 (지식이 추가되었을 수 있음)
      fetchProfile()
    } catch (error) {
      console.error('메시지 전송 실패:', error)
      setMessages(prev => [...prev, { 
        role: 'assistant', 
        content: '죄송합니다. 서버와 연결할 수 없습니다. API 서버가 실행 중인지 확인해주세요.' 
      }])
      setIsTyping(false)
    } finally {
      setLoading(false)
    }
  }

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      sendMessage()
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-purple-900 to-slate-900">
      <div className="container mx-auto p-4 md:p-8">
        {/* 헤더 */}
        <div className="text-center mb-8 animate-fade-in">
          <div className="flex items-center justify-center gap-3 mb-4">
            <Brain className="w-12 h-12 text-purple-400 animate-pulse" />
            <h1 className="text-4xl md:text-5xl font-bold text-white">
              온톨로지 기반 디지털 분신
            </h1>
          </div>
          <p className="text-purple-200 text-lg">
            지식 그래프와 AI를 결합한 지능형 에이전트
          </p>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* 프로필 패널 */}
          <div className="lg:col-span-1 space-y-4">
            <Card className="bg-slate-800/50 border-purple-500/30 backdrop-blur">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-purple-300">
                  <User className="w-5 h-5" />
                  프로필
                </CardTitle>
              </CardHeader>
              <CardContent className="space-y-4">
                {profile && (
                  <>
                    <div>
                      <h3 className="text-white font-semibold mb-2">{profile.name}</h3>
                      <p className="text-purple-200 text-sm">{profile.description}</p>
                    </div>
                  </>
                )}
              </CardContent>
            </Card>

            {/* 기술 */}
            {profile && profile.skills && profile.skills.length > 0 && (
              <Card className="bg-slate-800/50 border-purple-500/30 backdrop-blur">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-purple-300">
                    <Zap className="w-5 h-5" />
                    보유 기술
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-3">
                    {profile.skills.map((skill, idx) => (
                      <div key={idx}>
                        <div className="flex justify-between text-sm mb-1">
                          <span className="text-white">{skill.name}</span>
                          <span className="text-purple-300">{skill.level}/10</span>
                        </div>
                        <div className="w-full bg-slate-700 rounded-full h-2">
                          <div 
                            className="bg-gradient-to-r from-purple-500 to-pink-500 h-2 rounded-full transition-all duration-500"
                            style={{ width: `${skill.level * 10}%` }}
                          />
                        </div>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}

            {/* 지식 */}
            {profile && profile.knowledge && profile.knowledge.length > 0 && (
              <Card className="bg-slate-800/50 border-purple-500/30 backdrop-blur">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-purple-300">
                    <BookOpen className="w-5 h-5" />
                    지식 베이스
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <ScrollArea className="h-48">
                    <div className="space-y-2">
                      {profile.knowledge.map((k, idx) => (
                        <div key={idx} className="p-2 bg-slate-700/50 rounded">
                          <p className="text-white font-medium text-sm">{k.name}</p>
                          <p className="text-purple-200 text-xs mt-1">{k.description}</p>
                        </div>
                      ))}
                    </div>
                  </ScrollArea>
                </CardContent>
              </Card>
            )}

            {/* 관심사 */}
            {profile && profile.interests && profile.interests.length > 0 && (
              <Card className="bg-slate-800/50 border-purple-500/30 backdrop-blur">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-purple-300">
                    <Heart className="w-5 h-5" />
                    관심사
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="flex flex-wrap gap-2">
                    {profile.interests.map((interest, idx) => (
                      <span 
                        key={idx} 
                        className="px-3 py-1 bg-purple-500/20 text-purple-200 rounded-full text-sm"
                      >
                        {interest.name}
                      </span>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}

            {/* 목표 */}
            {profile && profile.goals && profile.goals.length > 0 && (
              <Card className="bg-slate-800/50 border-purple-500/30 backdrop-blur">
                <CardHeader>
                  <CardTitle className="flex items-center gap-2 text-purple-300">
                    <Target className="w-5 h-5" />
                    목표
                  </CardTitle>
                </CardHeader>
                <CardContent>
                  <div className="space-y-2">
                    {profile.goals.map((goal, idx) => (
                      <div key={idx} className="p-2 bg-slate-700/50 rounded">
                        <div className="flex items-center justify-between">
                          <p className="text-white font-medium text-sm">{goal.name}</p>
                          <span className="text-xs text-purple-300">P{goal.priority}</span>
                        </div>
                        <p className="text-purple-200 text-xs mt-1">{goal.description}</p>
                      </div>
                    ))}
                  </div>
                </CardContent>
              </Card>
            )}
          </div>

          {/* 채팅 패널 */}
          <div className="lg:col-span-2">
            <Card className="bg-slate-800/50 border-purple-500/30 backdrop-blur h-[calc(100vh-12rem)]">
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-purple-300">
                  <Sparkles className="w-5 h-5" />
                  대화
                </CardTitle>
                <CardDescription className="text-purple-200">
                  디지털 분신과 대화하며 지식을 탐색하세요
                </CardDescription>
              </CardHeader>
              <CardContent className="flex flex-col h-[calc(100%-8rem)]">
                {/* 메시지 영역 */}
                <ScrollArea className="flex-1 pr-4 mb-4">
                  <div className="space-y-4">
                    {messages.map((msg, idx) => (
                      <div 
                        key={idx} 
                        className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'} animate-slide-in`}
                      >
                        <div 
                          className={`max-w-[80%] p-4 rounded-lg ${
                            msg.role === 'user' 
                              ? 'bg-purple-600 text-white' 
                              : 'bg-slate-700 text-purple-100'
                          }`}
                        >
                          <div className="flex items-start gap-2">
                            {msg.role === 'assistant' && <Brain className="w-5 h-5 mt-1 flex-shrink-0" />}
                            <p className="whitespace-pre-wrap">{msg.content}</p>
                            {msg.role === 'user' && <User className="w-5 h-5 mt-1 flex-shrink-0" />}
                          </div>
                        </div>
                      </div>
                    ))}
                    {isTyping && (
                      <div className="flex justify-start">
                        <div className="bg-slate-700 text-purple-100 p-4 rounded-lg">
                          <div className="flex items-center gap-2">
                            <Brain className="w-5 h-5 animate-pulse" />
                            <div className="flex gap-1">
                              <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                              <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                              <div className="w-2 h-2 bg-purple-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                            </div>
                          </div>
                        </div>
                      </div>
                    )}
                  </div>
                </ScrollArea>

                {/* 입력 영역 */}
                <div className="flex gap-2">
                  <Input
                    value={inputMessage}
                    onChange={(e) => setInputMessage(e.target.value)}
                    onKeyPress={handleKeyPress}
                    placeholder="메시지를 입력하세요..."
                    disabled={loading}
                    className="flex-1 bg-slate-700 border-purple-500/30 text-white placeholder:text-purple-300/50"
                  />
                  <Button 
                    onClick={sendMessage}
                    disabled={loading || !inputMessage.trim()}
                    className="bg-purple-600 hover:bg-purple-700"
                  >
                    <Send className="w-4 h-4" />
                  </Button>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </div>
    </div>
  )
}

export default App
