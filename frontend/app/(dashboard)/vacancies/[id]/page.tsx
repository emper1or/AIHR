'use client';

import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useParams, useRouter } from 'next/navigation';
import { vacanciesApi, VacancyGenerateRequest } from '@/lib/api/vacancies';
import { candidatesApi } from '@/lib/api/candidates';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { useState } from 'react';
import Link from 'next/link';
import { Sparkles, ExternalLink } from 'lucide-react';
import { ResumeUploader } from '@/components/ResumeUploader';
import { MatchScoreBadge } from '@/components/MatchScoreBadge';

export default function VacancyDetailPage() {
  const params = useParams();
  const router = useRouter();
  const vacancyId = parseInt(params.id as string);
  const queryClient = useQueryClient();
  const [isGenerating, setIsGenerating] = useState(false);

  const { data: vacancy, isLoading } = useQuery({
    queryKey: ['vacancy', vacancyId],
    queryFn: () => vacanciesApi.get(vacancyId),
  });

  const { data: candidates } = useQuery({
    queryKey: ['candidates', { vacancy_id: vacancyId }],
    queryFn: () => candidatesApi.list({ vacancy_id: vacancyId }),
  });

  const generateMutation = useMutation({
    mutationFn: (data: VacancyGenerateRequest) =>
      vacanciesApi.generateDescription(vacancyId, data),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['vacancy', vacancyId] });
      setIsGenerating(false);
    },
  });

  const handleGenerate = () => {
    if (!vacancy) return;
    setIsGenerating(true);
    generateMutation.mutate({
      title: vacancy.title,
      requirements: vacancy.requirements,
      skills: vacancy.skills,
    });
  };

  if (isLoading) {
    return <div>Загрузка...</div>;
  }

  if (!vacancy) {
    return <div>Вакансия не найдена</div>;
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold">{vacancy.title}</h1>
          <p className="text-muted-foreground">{vacancy.location || 'Не указано'}</p>
        </div>
        <div className="flex gap-2">
          <Button
            variant="outline"
            onClick={handleGenerate}
            disabled={isGenerating}
          >
            <Sparkles className="mr-2 h-4 w-4" />
            {isGenerating ? 'Генерация...' : 'Сгенерировать описание'}
          </Button>
          <Link href={`/pipeline/${vacancyId}`}>
            <Button>
              <ExternalLink className="mr-2 h-4 w-4" />
              Открыть воронку
            </Button>
          </Link>
        </div>
      </div>

      <Card>
        <CardHeader>
          <CardTitle>Описание вакансии</CardTitle>
        </CardHeader>
        <CardContent>
          <p className="whitespace-pre-wrap">{vacancy.description || 'Нет описания'}</p>
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Загрузить резюме</CardTitle>
          <CardDescription>Загрузите резюме кандидатов для этой вакансии</CardDescription>
        </CardHeader>
        <CardContent>
          <ResumeUploader vacancyId={vacancyId} />
        </CardContent>
      </Card>

      <Card>
        <CardHeader>
          <CardTitle>Кандидаты</CardTitle>
          <CardDescription>Список кандидатов на эту вакансию</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            {candidates?.map((candidate) => (
              <div
                key={candidate.id}
                className="flex items-center justify-between p-4 border rounded-lg hover:bg-accent cursor-pointer"
                onClick={() => router.push(`/candidates/${candidate.id}`)}
              >
                <div>
                  <h3 className="font-medium">{candidate.full_name}</h3>
                  <p className="text-sm text-muted-foreground">{candidate.email}</p>
                </div>
                <div className="flex items-center gap-4">
                  <div className="text-sm font-medium capitalize">{candidate.status}</div>
                </div>
              </div>
            ))}
            {candidates?.length === 0 && (
              <p className="text-sm text-muted-foreground text-center py-8">
                Пока нет кандидатов. Загрузите резюме выше.
              </p>
            )}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
