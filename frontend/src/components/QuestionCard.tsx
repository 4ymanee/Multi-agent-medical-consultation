import React, { useState } from 'react';

interface QuestionCardProps {
  question: string;
  onAnswer: (answer: string) => void;
  questionCount: number;
}

export const QuestionCard: React.FC<QuestionCardProps> = ({ question, onAnswer, questionCount }) => {
  const [answer, setAnswer] = useState("");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (answer.trim()) {
      onAnswer(answer);
      setAnswer("");
    }
  };

  return (
    <div className="bg-white p-6 rounded-2xl shadow-xl border border-slate-100 max-w-lg w-full mx-auto animate-fade-in-up">
      <div className="flex justify-between items-center mb-4">
        <span className="bg-blue-100 text-blue-700 text-xs font-bold px-3 py-1 rounded-full uppercase tracking-wider">
          Question {questionCount}/5
        </span>
      </div>
      <h3 className="text-xl font-bold text-slate-800 mb-6">{question}</h3>
      <form onSubmit={handleSubmit}>
        <textarea
          value={answer}
          onChange={(e) => setAnswer(e.target.value)}
          placeholder="Votre réponse ici..."
          className="w-full p-4 border border-slate-200 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent outline-none transition-all resize-none min-h-[100px]"
        />
        <button
          type="submit"
          disabled={!answer.trim()}
          className="mt-4 w-full bg-blue-600 hover:bg-blue-700 text-white font-bold py-3 px-4 rounded-xl transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          Envoyer la réponse
        </button>
      </form>
    </div>
  );
};
