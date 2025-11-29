'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import { useMutation } from '@tanstack/react-query';
import { authApi } from '@/lib/api/auth';
import { useAuthStore } from '@/lib/store/auth-store';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';

export default function LoginPage() {
  const router = useRouter();
  const { setUser, isAuthenticated } = useAuthStore();
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [errorMessage, setErrorMessage] = useState('');

  // Redirect if already authenticated
  useEffect(() => {
    if (isAuthenticated) {
      router.push('/dashboard');
    }
  }, [isAuthenticated, router]);

  const loginMutation = useMutation({
    mutationFn: async (data: { email: string; password: string }) => {
      const response = await authApi.login(data);
      return response;
    },
    onSuccess: async (data) => {
      try {
        // Small delay to ensure token is saved
        await new Promise(resolve => setTimeout(resolve, 100));
        
        try {
          const user = await authApi.getCurrentUser();
          setUser(user);
        } catch (userError: any) {
          // If we can't get user but have token, still redirect
          // User will be fetched on dashboard page
        }
        
        router.push('/dashboard');
      } catch (error: any) {
        setErrorMessage('Ошибка при обработке ответа сервера');
      }
    },
    onError: (error: any) => {
      const message = error?.response?.data?.detail || 
                     error?.message || 
                     'Ошибка подключения к серверу';
      setErrorMessage(message);
    },
  });

  const handleSubmit = (e: React.FormEvent<HTMLFormElement>) => {
    e.preventDefault();
    e.stopPropagation();
    
    if (!email || !password) {
      setErrorMessage('Пожалуйста, заполните все поля');
      return;
    }
    
    setErrorMessage('');
    loginMutation.mutate({ email, password });
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-muted/50">
      <Card className="w-full max-w-md">
        <CardHeader>
          <CardTitle className="text-2xl">Вход в систему</CardTitle>
          <CardDescription>Введите ваши учетные данные</CardDescription>
        </CardHeader>
        <CardContent>
          <form onSubmit={handleSubmit} className="space-y-4" noValidate>
            <div>
              <label htmlFor="email" className="text-sm font-medium">
                Email
              </label>
              <Input
                id="email"
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
                className="mt-1"
              />
            </div>
            <div>
              <label htmlFor="password" className="text-sm font-medium">
                Пароль
              </label>
              <Input
                id="password"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
                className="mt-1"
              />
            </div>
            {(loginMutation.isError || errorMessage) && (
              <div className="text-sm text-destructive p-3 rounded-md bg-destructive/10">
                {errorMessage || 
                 loginMutation.error?.response?.data?.detail || 
                 loginMutation.error?.message || 
                 'Неверный email или пароль'}
              </div>
            )}
            <Button
              type="submit"
              className="w-full"
              disabled={loginMutation.isPending}
            >
              {loginMutation.isPending ? 'Вход...' : 'Войти'}
            </Button>
          </form>
        </CardContent>
      </Card>
    </div>
  );
}