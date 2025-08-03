import React, { useState } from 'react';
import { 
  Users, 
  MessageCircle, 
  Calendar, 
  CreditCard,
  Globe,
  Phone,
  Mail,
  MapPin,
  Heart,
  Clock
} from 'lucide-react';

const OwnerPortal = ({ user }) => {
  const [activeTab, setActiveTab] = useState('overview');

  // Mock data for owner portal - will be replaced with real API calls
  const ownerStats = {
    totalOwners: 156,
    activeConsultations: 8,
    scheduledAppointments: 23,
    pendingPayments: 5
  };

  const recentOwners = [
    {
      id: 'owner-1',
      name: 'Carlos Mendez',
      email: 'carlos.mendez@email.com',
      phone: '+34 600 123 456',
      pets: ['Luna'],
      lastVisit: '2024-03-10',
      language: 'Spanish',
      country: 'Spain'
    },
    {
      id: 'owner-2',
      name: 'Sarah Johnson',
      email: 'sarah.johnson@email.com',
      phone: '+44 7700 900123',
      pets: ['Whiskers'],
      lastVisit: '2024-03-08',
      language: 'English',
      country: 'United Kingdom'
    }
  ];

  const upcomingAppointments = [
    {
      id: 'apt-1',
      ownerName: 'Carlos Mendez',
      petName: 'Luna',
      date: '2024-03-15',
      time: '10:30',
      type: 'Checkup',
      status: 'Confirmed'
    },
    {
      id: 'apt-2',
      ownerName: 'Sarah Johnson',
      petName: 'Whiskers',
      date: '2024-03-15',
      time: '14:00',
      type: 'Follow-up',
      status: 'Pending Confirmation'
    }
  ];

  const tabs = [
    { id: 'overview', name: 'Overview', icon: Users },
    { id: 'communication', name: 'Communication', icon: MessageCircle },
    { id: 'appointments', name: 'Appointments', icon: Calendar },
    { id: 'payments', name: 'Payments', icon: CreditCard },
  ];

  const renderTabContent = () => {
    switch (activeTab) {
      case 'overview':
        return (
          <div className="space-y-6">
            {/* Stats Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              <div className="bg-white rounded-lg p-6 shadow-sm">
                <div className="flex items-center">
                  <div className="p-2 bg-blue-100 rounded-lg">
                    <Users className="w-6 h-6 text-blue-600" />
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Total Owners</p>
                    <p className="text-2xl font-bold text-gray-900">{ownerStats.totalOwners}</p>
                  </div>
                </div>
              </div>
              <div className="bg-white rounded-lg p-6 shadow-sm">
                <div className="flex items-center">
                  <div className="p-2 bg-green-100 rounded-lg">
                    <MessageCircle className="w-6 h-6 text-green-600" />
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Active Chats</p>
                    <p className="text-2xl font-bold text-gray-900">{ownerStats.activeConsultations}</p>
                  </div>
                </div>
              </div>
              <div className="bg-white rounded-lg p-6 shadow-sm">
                <div className="flex items-center">
                  <div className="p-2 bg-purple-100 rounded-lg">
                    <Calendar className="w-6 h-6 text-purple-600" />
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Scheduled</p>
                    <p className="text-2xl font-bold text-gray-900">{ownerStats.scheduledAppointments}</p>
                  </div>
                </div>
              </div>
              <div className="bg-white rounded-lg p-6 shadow-sm">
                <div className="flex items-center">
                  <div className="p-2 bg-orange-100 rounded-lg">
                    <CreditCard className="w-6 h-6 text-orange-600" />
                  </div>
                  <div className="ml-4">
                    <p className="text-sm font-medium text-gray-600">Pending Payments</p>
                    <p className="text-2xl font-bold text-gray-900">{ownerStats.pendingPayments}</p>
                  </div>
                </div>
              </div>
            </div>

            {/* Recent Owners */}
            <div className="bg-white rounded-lg shadow-sm">
              <div className="p-6 border-b border-gray-200">
                <h2 className="text-lg font-semibold text-gray-900">Recent Pet Owners</h2>
              </div>
              <div className="p-6">
                <div className="space-y-4">
                  {recentOwners.map((owner) => (
                    <div key={owner.id} className="flex items-center justify-between p-4 border border-gray-200 rounded-lg hover:bg-gray-50">
                      <div className="flex items-center space-x-4">
                        <div className="w-12 h-12 bg-gradient-to-br from-indigo-500 to-purple-600 rounded-full flex items-center justify-center">
                          <span className="text-white font-semibold">
                            {owner.name.split(' ').map(n => n[0]).join('')}
                          </span>
                        </div>
                        <div>
                          <h3 className="font-medium text-gray-900">{owner.name}</h3>
                          <div className="flex items-center space-x-4 text-sm text-gray-600 mt-1">
                            <div className="flex items-center">
                              <Mail className="w-3 h-3 mr-1" />
                              {owner.email}
                            </div>
                            <div className="flex items-center">
                              <Phone className="w-3 h-3 mr-1" />
                              {owner.phone}
                            </div>
                          </div>
                          <div className="flex items-center space-x-4 text-sm text-gray-500 mt-1">
                            <div className="flex items-center">
                              <Heart className="w-3 h-3 mr-1" />
                              Pets: {owner.pets.join(', ')}
                            </div>
                            <div className="flex items-center">
                              <Globe className="w-3 h-3 mr-1" />
                              {owner.language} • {owner.country}
                            </div>
                          </div>
                        </div>
                      </div>
                      <div className="text-right">
                        <p className="text-sm text-gray-600">Last visit</p>
                        <p className="text-sm font-medium text-gray-900">{owner.lastVisit}</p>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          </div>
        );

      case 'communication':
        return (
          <div className="bg-white rounded-lg shadow-sm">
            <div className="p-6 border-b border-gray-200">
              <h2 className="text-lg font-semibold text-gray-900">Communication Hub</h2>
              <p className="text-gray-600 mt-1">Connect with pet owners globally</p>
            </div>
            <div className="p-6">
              <div className="text-center py-12">
                <MessageCircle className="w-16 h-16 text-gray-300 mx-auto mb-4" />
                <h3 className="text-lg font-medium text-gray-900 mb-2">Communication Features</h3>
                <p className="text-gray-600 mb-6">
                  Multi-language chat, video consultations, and AI-powered assistance coming soon
                </p>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 max-w-2xl mx-auto">
                  <div className="p-4 border border-gray-200 rounded-lg">
                    <MessageCircle className="w-8 h-8 text-blue-500 mx-auto mb-2" />
                    <h4 className="font-medium text-gray-900">Instant Chat</h4>
                    <p className="text-sm text-gray-600">Real-time messaging with owners</p>
                  </div>
                  <div className="p-4 border border-gray-200 rounded-lg">
                    <Globe className="w-8 h-8 text-green-500 mx-auto mb-2" />
                    <h4 className="font-medium text-gray-900">Multi-language</h4>
                    <p className="text-sm text-gray-600">Automatic translation support</p>
                  </div>
                  <div className="p-4 border border-gray-200 rounded-lg">
                    <Users className="w-8 h-8 text-purple-500 mx-auto mb-2" />
                    <h4 className="font-medium text-gray-900">Video Calls</h4>
                    <p className="text-sm text-gray-600">Remote consultations</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        );

      case 'appointments':
        return (
          <div className="bg-white rounded-lg shadow-sm">
            <div className="p-6 border-b border-gray-200">
              <h2 className="text-lg font-semibold text-gray-900">Appointment Management</h2>
              <p className="text-gray-600 mt-1">Manage owner bookings and schedules</p>
            </div>
            <div className="p-6">
              <div className="space-y-4">
                {upcomingAppointments.map((appointment) => (
                  <div key={appointment.id} className="flex items-center justify-between p-4 border border-gray-200 rounded-lg">
                    <div className="flex items-center space-x-4">
                      <div className="w-12 h-12 bg-gradient-to-br from-blue-400 to-blue-600 rounded-full flex items-center justify-center">
                        <Calendar className="w-6 h-6 text-white" />
                      </div>
                      <div>
                        <h3 className="font-medium text-gray-900">{appointment.ownerName}</h3>
                        <p className="text-sm text-gray-600">Pet: {appointment.petName}</p>
                        <p className="text-sm text-gray-600">Type: {appointment.type}</p>
                      </div>
                    </div>
                    <div className="text-right">
                      <div className="flex items-center text-sm text-gray-600 mb-1">
                        <Calendar className="w-4 h-4 mr-1" />
                        {appointment.date}
                      </div>
                      <div className="flex items-center text-sm text-gray-600 mb-2">
                        <Clock className="w-4 h-4 mr-1" />
                        {appointment.time}
                      </div>
                      <span className={`inline-block px-2 py-1 rounded-full text-xs font-medium ${
                        appointment.status === 'Confirmed' ? 'bg-green-100 text-green-800' : 'bg-yellow-100 text-yellow-800'
                      }`}>
                        {appointment.status}
                      </span>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        );

      case 'payments':
        return (
          <div className="bg-white rounded-lg shadow-sm">
            <div className="p-6 border-b border-gray-200">
              <h2 className="text-lg font-semibold text-gray-900">Payment Framework</h2>
              <p className="text-gray-600 mt-1">Global payment processing infrastructure</p>
            </div>
            <div className="p-6">
              <div className="text-center py-12">
                <CreditCard className="w-16 h-16 text-gray-300 mx-auto mb-4" />
                <h3 className="text-lg font-medium text-gray-900 mb-2">Payment Processing</h3>
                <p className="text-gray-600 mb-6">
                  Multi-currency support with local payment methods and cryptocurrency options
                </p>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4 max-w-2xl mx-auto">
                  <div className="p-4 border border-gray-200 rounded-lg">
                    <CreditCard className="w-8 h-8 text-blue-500 mx-auto mb-2" />
                    <h4 className="font-medium text-gray-900">Traditional</h4>
                    <p className="text-sm text-gray-600">Cards, bank transfers</p>
                  </div>
                  <div className="p-4 border border-gray-200 rounded-lg">
                    <Globe className="w-8 h-8 text-green-500 mx-auto mb-2" />
                    <h4 className="font-medium text-gray-900">Local Methods</h4>
                    <p className="text-sm text-gray-600">Regional payment options</p>
                  </div>
                  <div className="p-4 border border-gray-200 rounded-lg">
                    <Users className="w-8 h-8 text-purple-500 mx-auto mb-2" />
                    <h4 className="font-medium text-gray-900">Cryptocurrency</h4>
                    <p className="text-sm text-gray-600">Bitcoin, Ethereum, more</p>
                  </div>
                </div>
              </div>
            </div>
          </div>
        );

      default:
        return null;
    }
  };

  return (
    <div className="p-6 max-w-7xl mx-auto">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 flex items-center">
          <Users className="w-8 h-8 mr-3 text-blue-500" />
          Global Owner Portal
        </h1>
        <p className="text-gray-600 mt-1">
          Connect with pet owners worldwide through unified communication
        </p>
      </div>

      {/* Tab Navigation */}
      <div className="border-b border-gray-200 mb-8">
        <nav className="-mb-px flex space-x-8">
          {tabs.map((tab) => {
            const Icon = tab.icon;
            return (
              <button
                key={tab.id}
                onClick={() => setActiveTab(tab.id)}
                className={`flex items-center space-x-2 py-2 px-1 border-b-2 font-medium text-sm ${
                  activeTab === tab.id
                    ? 'border-indigo-500 text-indigo-600'
                    : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                }`}
              >
                <Icon className="w-4 h-4" />
                <span>{tab.name}</span>
              </button>
            );
          })}
        </nav>
      </div>

      {/* Tab Content */}
      {renderTabContent()}
    </div>
  );
};

export default OwnerPortal;