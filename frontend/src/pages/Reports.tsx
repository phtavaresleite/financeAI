import { useMonthlyData } from '../hooks/useAnalytics'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts'

export default function Reports() {
  const { data, loading } = useMonthlyData(6)

  if (loading) {
    return <div className="animate-pulse"><div className="h-96 bg-gray-200 rounded-lg"></div></div>
  }

  const chartData = data.map((m) => ({
    month: m.month,
    Receitas: m.income,
    Despesas: m.expense,
    'Lucro': m.income - m.expense,
  }))

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold">Relatórios</h1>

      <div className="card p-6">
        <h2 className="text-lg font-semibold mb-4">Resumo Mensal</h2>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b">
                <th className="text-left py-2">Mês</th>
                <th className="text-right py-2">Receitas</th>
                <th className="text-right py-2">Despesas</th>
                <th className="text-right py-2">Saldo</th>
              </tr>
            </thead>
            <tbody>
              {data.map((m) => (
                <tr key={m.month} className="border-b">
                  <td className="py-2">{m.month}</td>
                  <td className="text-right text-green-600">R$ {m.income.toLocaleString('pt-BR')}</td>
                  <td className="text-right text-red-600">R$ {m.expense.toLocaleString('pt-BR')}</td>
                  <td className={`text-right font-medium ${m.income - m.expense >= 0 ? 'text-green-600' : 'text-red-600'}`}>
                    R$ {(m.income - m.expense).toLocaleString('pt-BR')}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="card p-6">
        <h2 className="text-lg font-semibold mb-4">Gráfico de Evolução</h2>
        <div className="h-80">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={chartData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="month" />
              <YAxis />
              <Tooltip formatter={(value: number) => `R$ ${value.toLocaleString('pt-BR')}`} />
              <Legend />
              <Bar dataKey="Receitas" fill="#10b981" name="Receitas" />
              <Bar dataKey="Despesas" fill="#ef4444" name="Despesas" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  )
}