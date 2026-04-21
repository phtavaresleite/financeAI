import { useForecast, useAnomalies, useInsights } from '../hooks/useAnalytics'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'

export default function AIInsights() {
  const { data: forecast, loading: forecastLoading } = useForecast()
  const { data: anomalies, loading: anomaliesLoading } = useAnomalies()
  const { data: insights, loading: insightsLoading } = useInsights()

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">IA Insights</h1>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card p-6">
          <h2 className="text-lg font-semibold mb-4 flex items-center">
            <span className="w-2 h-2 bg-primary-500 rounded-full mr-2"></span>
            Previsão de Fluxo de Caixa
          </h2>
          {forecastLoading ? (
            <div className="h-64 flex items-center justify-center">Carregando...</div>
          ) : forecast?.forecasts ? (
            <>
              <div className="grid grid-cols-3 gap-4 mb-4">
                <div className="bg-primary-50 rounded-lg p-3">
                  <p className="text-sm text-gray-500">Saldo Atual</p>
                  <p className="text-lg font-bold text-primary-600">R$ {forecast.current_balance.toLocaleString('pt-BR')}</p>
                </div>
                <div className="bg-blue-50 rounded-lg p-3">
                  <p className="text-sm text-gray-500">Média Diária</p>
                  <p className="text-lg font-bold text-blue-600">R$ {forecast.avg_daily_net.toLocaleString('pt-BR')}</p>
                </div>
                <div className="bg-purple-50 rounded-lg p-3">
                  <p className="text-sm text-gray-500">Confiança</p>
                  <p className="text-lg font-bold text-purple-600">{(forecast.confidence * 100).toFixed(0)}%</p>
                </div>
              </div>
              <div className="h-64">
                <ResponsiveContainer width="100%" height="100%">
                  <LineChart data={forecast.forecasts.map((f) => ({
                    date: f.date.slice(5),
                    saldo: f.predicted_balance,
                  }))}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="date" />
                    <YAxis />
                    <Tooltip formatter={(value: number) => `R$ ${value.toLocaleString('pt-BR')}`} />
                    <Line type="monotone" dataKey="saldo" stroke="#3B82F6" strokeWidth={2} dot={false} />
                  </LineChart>
                </ResponsiveContainer>
              </div>
            </>
          ) : (
            <p className="text-gray-500">Dados insuficientes para previsão</p>
          )}
        </div>

        <div className="card p-6">
          <h2 className="text-lg font-semibold mb-4 flex items-center">
            <span className="w-2 h-2 bg-red-500 rounded-full mr-2"></span>
            Detecção de Anomalias
          </h2>
          {anomaliesLoading ? (
            <div className="h-64 flex items-center justify-center">Carregando...</div>
          ) : anomalies.length > 0 ? (
            <div className="space-y-3 max-h-72 overflow-y-auto">
              {anomalies.map((a, i) => (
                <div key={i} className={`p-3 rounded-lg border-l-4 ${
                  a.severity === 'high' ? 'bg-red-50 border-red-500' : 'bg-yellow-50 border-yellow-500'
                }`}>
                  <div className="flex justify-between">
                    <p className="font-medium">{a.description}</p>
                    <span className={`text-xs px-2 py-1 rounded ${
                      a.severity === 'high' ? 'bg-red-100 text-red-700' : 'bg-yellow-100 text-yellow-700'
                    }`}>
                      {a.severity === 'high' ? 'Alto' : 'Médio'}
                    </span>
                  </div>
                  <p className="text-sm text-gray-500">R$ {a.amount.toLocaleString('pt-BR')} • {a.category}</p>
                  <p className="text-xs text-gray-400">Esperado: {a.expected_range}</p>
                </div>
              ))}
            </div>
          ) : (
            <p className="text-gray-500 text-center py-8">Nenhuma anomalia detectada</p>
          )}
        </div>
      </div>

      <div className="card p-6">
        <h2 className="text-lg font-semibold mb-4 flex items-center">
          <span className="w-2 h-2 bg-green-500 rounded-full mr-2"></span>
          Insights Automáticos
        </h2>
        {insightsLoading ? (
          <div className="flex items-center justify-center py-8">Carregando...</div>
        ) : insights.length > 0 ? (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {insights.map((insight, i) => (
              <div key={i} className={`p-4 rounded-lg border ${
                insight.type === 'alert' ? 'bg-red-50 border-red-200' :
                insight.type === 'warning' ? 'bg-yellow-50 border-yellow-200' :
                'bg-gray-50 border-gray-200'
              }`}>
                <p className="font-medium mb-1">{insight.title}</p>
                <p className="text-sm text-gray-600">{insight.description}</p>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-500 text-center py-8">Nenhum insight disponível</p>
        )}
      </div>
    </div>
  )
}