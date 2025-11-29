'use client';

import { useQuery } from '@tanstack/react-query';
import { useParams, useRouter } from 'next/navigation';
import { candidatesApi } from '@/lib/api/candidates';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs';
import { Badge } from '@/components/ui/badge';
import { AISummary } from '@/components/AISummary';
import { MatchScoreBadge } from '@/components/MatchScoreBadge';

export default function CandidateDetailPage() {
  const params = useParams();
  const router = useRouter();
  const candidateId = parseInt(params.id as string);

  const { data: candidate, isLoading } = useQuery({
    queryKey: ['candidate', candidateId],
    queryFn: () => candidatesApi.get(candidateId),
  });

  if (isLoading) {
    return <div>Загрузка...</div>;
  }

  if (!candidate) {
    return <div>Кандидат не найден</div>;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">{candidate.full_name}</h1>
          <p className="text-muted-foreground">{candidate.email}</p>
        </div>
        <div className="flex items-center gap-2">
          <Badge variant="outline" className="capitalize">
            {candidate.status}
          </Badge>
        </div>
      </div>

      <Tabs defaultValue="info" className="w-full">
        <TabsList>
          <TabsTrigger value="info">Информация</TabsTrigger>
          <TabsTrigger value="resume">Резюме</TabsTrigger>
          <TabsTrigger value="skills">Навыки</TabsTrigger>
          <TabsTrigger value="experience">Опыт</TabsTrigger>
          <TabsTrigger value="ai">AI Summary</TabsTrigger>
        </TabsList>

        <TabsContent value="info" className="space-y-4">
          <Card>
            <CardHeader>
              <CardTitle>Контактная информация</CardTitle>
            </CardHeader>
            <CardContent>
              <div className="space-y-4">
                <div>
                  <label className="text-sm font-medium">Email</label>
                  <p className="text-sm text-muted-foreground">{candidate.email || 'Не указан'}</p>
                </div>
                <div>
                  <label className="text-sm font-medium">Телефон</label>
                  <p className="text-sm text-muted-foreground">{candidate.phone || 'Не указан'}</p>
                </div>
                <div>
                  <label className="text-sm font-medium">Статус</label>
                  <p className="text-sm text-muted-foreground capitalize">{candidate.status}</p>
                </div>
              </div>
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="resume">
          <Card>
            <CardHeader>
              <CardTitle>Резюме</CardTitle>
              <CardDescription>Оригинальное резюме кандидата</CardDescription>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-muted-foreground">
                Резюме будет отображаться здесь после обработки
              </p>
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="skills">
          <Card>
            <CardHeader>
              <CardTitle>Навыки</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-muted-foreground">
                Навыки будут отображаться здесь после обработки резюме
              </p>
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="experience">
          <Card>
            <CardHeader>
              <CardTitle>Опыт работы</CardTitle>
            </CardHeader>
            <CardContent>
              <p className="text-sm text-muted-foreground">
                Опыт работы будет отображаться здесь после обработки резюме
              </p>
            </CardContent>
          </Card>
        </TabsContent>

        <TabsContent value="ai">
          <AISummary summary="• Опытный специалист с сильным техническим бэкграундом\n• Проверенный опыт в разработке\n• Хорошее соответствие навыков" />
        </TabsContent>
      </Tabs>

      <div className="flex gap-2">
        <Button>Пригласить</Button>
        <Button variant="outline">Переместить</Button>
        <Button variant="destructive">Отклонить</Button>
      </div>
    </div>
  );
}
