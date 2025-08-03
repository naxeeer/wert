import { useState, useEffect } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Users, BookOpen, ClipboardCheck, TrendingUp } from 'lucide-react'

const Dashboard = () => {
  const [stats, setStats] = useState({
    totalStudents: 0,
    totalCourses: 0,
    todayAttendance: 0,
    activeExams: 0
  })

  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchDashboardStats()
  }, [])

  const fetchDashboardStats = async () => {
    try {
      // Fetch statistics from API
      const [studentsRes, coursesRes, attendanceRes] = await Promise.all([
        fetch('/api/students'),
        fetch('/api/courses'),
        fetch('/api/attendance')
      ])

      const students = await studentsRes.json()
      const courses = await coursesRes.json()
      const attendance = await attendanceRes.json()

      // Calculate today's attendance
      const today = new Date().toISOString().split('T')[0]
      const todayAttendance = Array.isArray(attendance) 
        ? attendance.filter(log => log.timestamp?.startsWith(today)).length 
        : 0

      // Get today's courses
      const todayCoursesRes = await fetch('/api/courses/today')
      const todayCourses = await todayCoursesRes.json()

      setStats({
        totalStudents: Array.isArray(students) ? students.length : 0,
        totalCourses: Array.isArray(courses) ? courses.length : 0,
        todayAttendance,
        activeExams: Array.isArray(todayCourses) ? todayCourses.length : 0
      })
    } catch (error) {
      console.error('Error fetching dashboard stats:', error)
      // Set default values on error
      setStats({
        totalStudents: 0,
        totalCourses: 0,
        todayAttendance: 0,
        activeExams: 0
      })
    } finally {
      setLoading(false)
    }
  }

  const statCards = [
    {
      title: 'Total Students',
      value: stats.totalStudents,
      description: 'Registered students',
      icon: Users,
      color: 'text-blue-600'
    },
    {
      title: 'Total Courses',
      value: stats.totalCourses,
      description: 'Available courses',
      icon: BookOpen,
      color: 'text-green-600'
    },
    {
      title: 'Today\'s Attendance',
      value: stats.todayAttendance,
      description: 'Students verified today',
      icon: ClipboardCheck,
      color: 'text-purple-600'
    },
    {
      title: 'Active Exams',
      value: stats.activeExams,
      description: 'Exams scheduled today',
      icon: TrendingUp,
      color: 'text-orange-600'
    }
  ]

  if (loading) {
    return (
      <div className="space-y-6">
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {[1, 2, 3, 4].map((i) => (
            <Card key={i} className="animate-pulse">
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <div className="h-4 bg-gray-200 rounded w-24"></div>
                <div className="h-4 w-4 bg-gray-200 rounded"></div>
              </CardHeader>
              <CardContent>
                <div className="h-8 bg-gray-200 rounded w-16 mb-2"></div>
                <div className="h-3 bg-gray-200 rounded w-32"></div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Statistics Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {statCards.map((stat, index) => {
          const Icon = stat.icon
          return (
            <Card key={index}>
              <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
                <CardTitle className="text-sm font-medium text-gray-600">
                  {stat.title}
                </CardTitle>
                <Icon className={`h-4 w-4 ${stat.color}`} />
              </CardHeader>
              <CardContent>
                <div className="text-2xl font-bold">{stat.value}</div>
                <p className="text-xs text-gray-500 mt-1">
                  {stat.description}
                </p>
              </CardContent>
            </Card>
          )
        })}
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <Card>
          <CardHeader>
            <CardTitle>Quick Actions</CardTitle>
            <CardDescription>Common tasks and operations</CardDescription>
          </CardHeader>
          <CardContent className="space-y-3">
            <div className="flex flex-col space-y-2">
              <button className="text-left p-3 rounded-lg border hover:bg-gray-50 transition-colors">
                <div className="font-medium">Add New Student</div>
                <div className="text-sm text-gray-500">Register a new student in the system</div>
              </button>
              <button className="text-left p-3 rounded-lg border hover:bg-gray-50 transition-colors">
                <div className="font-medium">Schedule Exam</div>
                <div className="text-sm text-gray-500">Set up a new exam session</div>
              </button>
              <button className="text-left p-3 rounded-lg border hover:bg-gray-50 transition-colors">
                <div className="font-medium">View Attendance</div>
                <div className="text-sm text-gray-500">Check today's attendance records</div>
              </button>
            </div>
          </CardContent>
        </Card>

        <Card>
          <CardHeader>
            <CardTitle>System Status</CardTitle>
            <CardDescription>Current system information</CardDescription>
          </CardHeader>
          <CardContent className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-sm text-gray-600">Database Connection</span>
              <span className="text-sm text-green-600 font-medium">Connected</span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm text-gray-600">Arduino Terminal</span>
              <span className="text-sm text-orange-600 font-medium">Not Connected</span>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm text-gray-600">Last Sync</span>
              <span className="text-sm text-gray-600">{new Date().toLocaleTimeString()}</span>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Recent Activity */}
      <Card>
        <CardHeader>
          <CardTitle>Recent Activity</CardTitle>
          <CardDescription>Latest system activities and logs</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-3">
            <div className="flex items-center space-x-3 text-sm">
              <div className="w-2 h-2 bg-green-500 rounded-full"></div>
              <span className="text-gray-600">System started successfully</span>
              <span className="text-gray-400 ml-auto">{new Date().toLocaleTimeString()}</span>
            </div>
            <div className="flex items-center space-x-3 text-sm">
              <div className="w-2 h-2 bg-blue-500 rounded-full"></div>
              <span className="text-gray-600">Dashboard loaded</span>
              <span className="text-gray-400 ml-auto">{new Date().toLocaleTimeString()}</span>
            </div>
            <div className="flex items-center space-x-3 text-sm">
              <div className="w-2 h-2 bg-orange-500 rounded-full"></div>
              <span className="text-gray-600">Waiting for Arduino connection</span>
              <span className="text-gray-400 ml-auto">{new Date().toLocaleTimeString()}</span>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}

export default Dashboard

