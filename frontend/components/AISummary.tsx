'use client';

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Skeleton } from '@/components/ui/skeleton';

interface AISummaryProps {
  summary?: string;
  isLoading?: boolean;
}

export function AISummary({ summary, isLoading }: AISummaryProps) {
  if (isLoading) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>AI Summary</CardTitle>
          <CardDescription>Анализ резюме</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-2">
            {[1, 2, 3, 4, 5].map((i) => (
              <Skeleton key={i} className="h-4 w-full" />
            ))}
          </div>
        </CardContent>
      </Card>
    );
  }

  if (!summary) {
    return (
      <Card>
        <CardHeader>
          <CardTitle>AI Summary</CardTitle>
          <CardDescription>Анализ резюме</CardDescription>
        </CardHeader>
        <CardContent>
          <p className="text-sm text-muted-foreground">AI анализ еще не выполнен</p>
        </CardContent>
      </Card>
    );
  }

  const points = summary.split('\n').filter((line) => line.trim().startsWith('•'));

  return (
    <Card>
      <CardHeader>
        <CardTitle>AI Summary</CardTitle>
        <CardDescription>Ключевые моменты резюме</CardDescription>
      </CardHeader>
      <CardContent>
        <ul className="space-y-2">
          {points.map((point, index) => (
            <li key={index} className="text-sm">
              {point.trim()}
            </li>
          ))}
        </ul>
      </CardContent>
    </Card>
  );
}

