'use client';

import { useQuery } from '@tanstack/react-query';
import { vacanciesApi } from '@/lib/api/vacancies';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import Link from 'next/link';
import { Plus } from 'lucide-react';

export default function VacanciesPage() {
  const { data: vacancies, isLoading } = useQuery({
    queryKey: ['vacancies'],
    queryFn: () => vacanciesApi.list(),
  });

  if (isLoading) {
    return <div>Загрузка...</div>;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">Вакансии</h1>
          <p className="text-muted-foreground">Управление вакансиями</p>
        </div>
        <Button>
          <Plus className="mr-2 h-4 w-4" />
          Создать вакансию
        </Button>
      </div>

      <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
        {vacancies?.map((vacancy) => (
          <Link key={vacancy.id} href={`/vacancies/${vacancy.id}`}>
            <Card className="hover:shadow-lg transition-shadow cursor-pointer">
              <CardHeader>
                <CardTitle>{vacancy.title}</CardTitle>
                <CardDescription>{vacancy.location || 'Не указано'}</CardDescription>
              </CardHeader>
              <CardContent>
                <p className="text-sm text-muted-foreground line-clamp-2">
                  {vacancy.description || 'Нет описания'}
                </p>
              </CardContent>
            </Card>
          </Link>
        ))}
      </div>
    </div>
  );
}

