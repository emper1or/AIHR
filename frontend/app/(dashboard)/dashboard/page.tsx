'use client';

import { useQuery } from '@tanstack/react-query';
import { candidatesApi } from '@/lib/api/candidates';
import { vacanciesApi } from '@/lib/api/vacancies';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Users, Briefcase, TrendingUp } from 'lucide-react';

export default function DashboardPage() {
  const { data: candidates } = useQuery({
    queryKey: ['candidates'],
    queryFn: () => candidatesApi.list(),
  });

  const { data: vacancies } = useQuery({
    queryKey: ['vacancies'],
    queryFn: () => vacanciesApi.list(),
  });

  const newCandidates = candidates?.filter((c) => c.status === 'new').length || 0;
  const inProgress = candidates?.filter((c) => 
    ['selected', 'screening', 'interview'].includes(c.status)
  ).length || 0;
  const topCandidates = candidates?.filter((c) => {
    // This would need match score data
    return c.status !== 'rejected';
  }).length || 0;

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold">Панель управления</h1>
        <p className="text-muted-foreground">Обзор вашей деятельности</p>
      </div>

      <div className="grid gap-4 md:grid-cols-3">
        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Новые отклики</CardTitle>
            <Users className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{newCandidates}</div>
            <p className="text-xs text-muted-foreground">Требуют внимания</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">В работе</CardTitle>
            <Briefcase className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{inProgress}</div>
            <p className="text-xs text-muted-foreground">Активные процессы</p>
          </CardContent>
        </Card>

        <Card>
          <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
            <CardTitle className="text-sm font-medium">Лучшие кандидаты</CardTitle>
            <TrendingUp className="h-4 w-4 text-muted-foreground" />
          </CardHeader>
          <CardContent>
            <div className="text-2xl font-bold">{topCandidates}</div>
            <p className="text-xs text-muted-foreground">Высокий match score</p>
          </CardContent>
        </Card>
      </div>
    </div>
  );
}

