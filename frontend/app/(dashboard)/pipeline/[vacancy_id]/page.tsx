'use client';

import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { useParams } from 'next/navigation';
import { pipelineApi, StageType } from '@/lib/api/pipeline';
import { candidatesApi } from '@/lib/api/candidates';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import {
  DndContext,
  DragEndEvent,
  DragOverlay,
  DragStartEvent,
  PointerSensor,
  useSensor,
  useSensors,
} from '@dnd-kit/core';
import {
  SortableContext,
  verticalListSortingStrategy,
} from '@dnd-kit/sortable';
import { useState } from 'react';

const stages: { type: StageType; label: string }[] = [
  { type: 'new', label: 'Новые' },
  { type: 'selected', label: 'Отобранные' },
  { type: 'screening', label: 'Скрининг' },
  { type: 'interview', label: 'Интервью' },
  { type: 'offer', label: 'Оффер' },
];

export default function PipelinePage() {
  const params = useParams();
  const vacancyId = parseInt(params.vacancy_id as string);
  const queryClient = useQueryClient();
  const [activeId, setActiveId] = useState<number | null>(null);

  const { data: pipelineStages } = useQuery({
    queryKey: ['pipeline', vacancyId],
    queryFn: () => pipelineApi.get(vacancyId),
  });

  const { data: candidates } = useQuery({
    queryKey: ['candidates', { vacancy_id: vacancyId }],
    queryFn: () => candidatesApi.list({ vacancy_id: vacancyId }),
  });

  const moveMutation = useMutation({
    mutationFn: pipelineApi.move,
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['pipeline', vacancyId] });
      queryClient.invalidateQueries({ queryKey: ['candidates'] });
    },
  });

  const sensors = useSensors(
    useSensor(PointerSensor, {
      activationConstraint: {
        distance: 8,
      },
    })
  );

  const handleDragStart = (event: DragStartEvent) => {
    setActiveId(event.active.id as number);
  };

  const handleDragEnd = (event: DragEndEvent) => {
    const { active, over } = event;
    setActiveId(null);

    if (!over) return;

    const candidateId = active.id as number;
    const toStage = over.id as StageType;

    // Find current stage
    const candidate = candidates?.find((c) => c.id === candidateId);
    if (!candidate) return;

    const fromStage = candidate.status as StageType;

    if (fromStage !== toStage) {
      moveMutation.mutate({
        candidate_id: candidateId,
        from_stage: fromStage,
        to_stage: toStage,
      });
    }
  };

  const getCandidatesForStage = (stageType: StageType) => {
    return candidates?.filter((c) => c.status === stageType) || [];
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold">Воронка подбора</h1>
        <p className="text-muted-foreground">Управление этапами кандидатов</p>
      </div>

      <DndContext
        sensors={sensors}
        collisionDetection={closestCenter}
        onDragStart={handleDragStart}
        onDragEnd={handleDragEnd}
      >
        <div className="grid grid-cols-5 gap-4">
          {stages.map((stage) => {
            const stageCandidates = getCandidatesForStage(stage.type);
            return (
              <Card key={stage.type} className="min-h-[400px]">
                <CardHeader>
                  <CardTitle className="text-sm font-medium">
                    {stage.label}
                  </CardTitle>
                  <div className="text-xs text-muted-foreground">
                    {stageCandidates.length} кандидатов
                  </div>
                </CardHeader>
                <CardContent>
                  <SortableContext
                    items={stageCandidates.map((c) => c.id)}
                    strategy={verticalListSortingStrategy}
                  >
                    <div className="space-y-2">
                      {stageCandidates.map((candidate) => (
                        <Card
                          key={candidate.id}
                          className="p-3 cursor-move hover:shadow-md transition-shadow"
                          data-id={candidate.id}
                        >
                          <div className="text-sm font-medium">
                            {candidate.full_name}
                          </div>
                          <div className="text-xs text-muted-foreground">
                            {candidate.email}
                          </div>
                        </Card>
                      ))}
                    </div>
                  </SortableContext>
                </CardContent>
              </Card>
            );
          })}
        </div>
        <DragOverlay>
          {activeId ? (
            <Card className="p-3 w-48">
              <div className="text-sm font-medium">
                {candidates?.find((c) => c.id === activeId)?.full_name}
              </div>
            </Card>
          ) : null}
        </DragOverlay>
      </DndContext>
    </div>
  );
}

