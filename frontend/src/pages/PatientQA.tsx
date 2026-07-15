import React, { useState, useEffect } from 'react';
import { getState, resumeWithAnswer } from '../api/consultation';
import type { ConsultationState } from '../api/consultation';
import { QuestionCard } from '../components/QuestionCard';

interface Props {
  threadId: string;
  onNext: () => void;
}

export const PatientQA: React.FC<Props> = ({ threadId, onNext }) => {
  const [state, setState] = useState<ConsultationState | null>(null);
  const [loading, setLoading] = useState(true);

  const fetchState = async () => {
    try {
      const data = await getState(threadId);
      setState(data);
      if (data.next === "physician_review") {
        onNext();
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchState();
  }, [threadId]);

  const handleAnswer = async (answer: string) => {
    setLoading(true);
    try {
      const data = await resumeWithAnswer(threadId, answer);
      setState(data);
      if (data.next === "physician_review") {
        onNext();
      }
    } catch (e) {
      console.error(e);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center mt-20 text-slate-500 animate-pulse">Chargement de la prochaine question...</div>;
  if (!state) return null;

  return (
    <div className="max-w-2xl mx-auto mt-12">
      <div className="text-center mb-8">
        <h2 className="text-2xl font-bold text-slate-800">Recueil d'Informations</h2>
        <p className="text-slate-500">L'assistant IA a besoin de quelques précisions.</p>
      </div>
      
      {state.current_question && (
        <QuestionCard 
          question={state.current_question}
          questionCount={state.question_count}
          onAnswer={handleAnswer}
        />
      )}
    </div>
  );
};
