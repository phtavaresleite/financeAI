import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, PieChart, Pie, Cell, LineChart, Line } from 'recharts'
import { useDashboard, useMonthlyData } from '../hooks/useAnalytics'
import { format } from 'date-fns'
import { ptBR } from 'date-fns/locale'

export default function Dashboard() {
  const { data, loading } = useDashboard()
  const { data: monthlyData } = useMonthlyData(6)

  if (loading) {
    return <div className="animate-pulse"><div className="h-96 bg-gray-200 rounded-lg"></div></div>
  }

  const chartData = monthlyData.map((m) => ({
    month: m.month.slice(5),
    Receitas: m.income,
    Despesas: m.expense,
  }))

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-bold text-gray-900 dark:text-white">Dashboard</h1>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <StatCard
          title="Saldo Atual"
          value={`R$ ${data?.current_balance?.toLocaleString('pt-BR') || '0,00'}`}
          color="primary"
        />
        <StatCard
          title="Receitas do Mês"
          value={`R$ ${data?.total_income_month?.toLocaleString('pt-BR') || '0,00'}`}
          color="success"
        />
        <StatCard
          title="Despesas do Mês"
          value={`R$ ${data?.total_expense_month?.toLocaleString('pt-BR') || '0,00'}`}
          color="danger"
        />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="card p-6">
          <h2 className="text-lg font-semibold mb-4">Receitas vs Despesas</h2>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={chartData}>
                <CartesianGrid strokeDasharray="3 3" />
                <XAxis dataKey="month" />
                <YAxis />
                <Tooltip formatter={(value: number) => `R$ ${value.toLocaleString('pt-BR')}`} />
                <Bar dataKey="Receitas" fill="#10b981" radius={[4, 4, 0, 0]} />
                <Bar dataKey="Despesas" fill="#ef4444" radius={[4, 4, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>

        <div className="card p-6">
          <h2 className="text-lg font-semibold mb-4">Gastos por Categoria</h2>
          <div className="h-64">
            <ResponsiveContainer width="100%" height="100%">
              <PieChart>
                <Pie
                  data={data?.expenses_by_category?.map((c) => ({
                    name: c.category__name || 'Sem categoria',
                    value: c.value,
                  }))}
                  dataKey="value"
                  nameKey="name"
                  cx="50%"
                  cy="50%"
                  outerRadius={80}
                  label={({ name, percent }) => `${name} (${(percent * 100).toFixed(0)}%)`}
                >
                  {(data?.expenses_by_category || []).map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                  ))}
                </Pie>
                <Tooltip formatter={(value: number) => `R$ ${value.toLocaleString('pt-BR')}`} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      <div className="card p-6">
        <h2 className="text-lg font-semibold mb-4">Transações Recentes</h2>
        <div className="space-y-3">
          {data?.recent_transactions?.map((t) => (
            <div key={t.id} className="flex justify-between items-center py-2 border-b border-gray-100 dark:border-gray-700 last:border-0">
              <div>
                <p className="font-medium">{t.description}</p>
                <p className="text-sm text-gray-500">{t.category} • {format(new Date(t.date), "d 'de' MMM", { locale: ptBR })}</p>
              </div>
              <div className={`text-right font-medium ${t.type === 'income' ? 'text-green-600' : 'text-red-600'}`}>
                {t.type === 'income' ? '+' : '-'} R$ {t.amount.toLocaleString('pt-BR')}
              </div>
            </div>
          ))}
          {(!data?.recent_transactions || data.recent_transactions.length === 0) && (
            <p className="text-gray-500 text-center py-4">Nenhuma transação encontrada</p>
          )}
        </div>
      </div>
    </div>
  )
}

function StatCard({ title, value, color }: { title: string; value: string; color: 'primary' | 'success' | 'danger' }) {
  const colors = {
    primary: 'bg-primary-50 text-primary-600',
    success: 'bg-green-50 text-green-600',
    danger: 'bg-red-50 text-red-600',
  }

  return (
    <div className="card p-6">
      <p className="text-sm text-gray-500 mb-1">{title}</p>
      <p className={`text-2xl font-bold ${colors[color].split(' ')[1]}`}>{value}</p>
    </div>
  )
}

const COLORS = ['#3B82F6', '#10B981', '#F59E0B', '#EF4444', '#8B5CF6', '#EC4899', '#06B6D4', '#84CC16']