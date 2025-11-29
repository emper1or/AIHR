'use client';

import { useQuery } from '@tanstack/react-query';
import { candidatesApi } from '@/lib/api/candidates';
import { Card, CardContent } from '@/components/ui/card';
import { Input } from '@/components/ui/input';
import { useRouter } from 'next/navigation';
import { useState } from 'react';

export default function CandidatesPage() {
  const router = useRouter();
  const [search, setSearch] = useState('');
  
  const { data: candidates, isLoading } = useQuery({
    queryKey: ['candidates'],
    queryFn: () => candidatesApi.list(),
  });

  const filteredCandidates = candidates?.filter((c) =>
    c.full_name.toLowerCase().includes(search.toLowerCase()) ||
    c.email?.toLowerCase().includes(search.toLowerCase())
  );

  if (isLoading) {
    return <div>Загрузка...</div>;
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold">Кандидаты</h1>
        <p className="text-muted-foreground">Управление кандидатами</p>
      </div>

      <Input
        placeholder="Поиск кандидатов..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="max-w-md"
      />

      <div className="grid gap-4">
        {filteredCandidates?.map((candidate) => (
          <Card
            key={candidate.id}
            className="hover:shadow-lg transition-shadow cursor-pointer"
            onClick={() => router.push(`/candidates/${candidate.id}`)}
          >
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <h3 className="text-lg font-semibold">{candidate.full_name}</h3>
                  <p className="text-sm text-muted-foreground">{candidate.email}</p>
                </div>
                <div className="text-right">
                  <div className="text-sm font-medium capitalize">{candidate.status}</div>
                </div>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>
    </div>
  );
}

