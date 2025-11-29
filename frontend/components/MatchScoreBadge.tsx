'use client';

import { Badge } from '@/components/ui/badge';
import { cn } from '@/lib/utils';

interface MatchScoreBadgeProps {
  score: number;
  className?: string;
}

export function MatchScoreBadge({ score, className }: MatchScoreBadgeProps) {
  const getVariant = (score: number) => {
    if (score >= 80) return 'default';
    if (score >= 60) return 'secondary';
    return 'outline';
  };

  const getColor = (score: number) => {
    if (score >= 80) return 'text-green-600';
    if (score >= 60) return 'text-yellow-600';
    return 'text-gray-600';
  };

  return (
    <Badge variant={getVariant(score)} className={cn(className)}>
      <span className={getColor(score)}>{score.toFixed(0)}%</span>
    </Badge>
  );
}

