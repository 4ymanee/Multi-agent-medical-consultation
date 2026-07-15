import React, { useState } from 'react';
import { StepIndicator } from './components/StepIndicator';
import { StartConsultation } from './pages/StartConsultation';
import { PatientQA } from './pages/PatientQA';
import { PhysicianReview } from './pages/PhysicianReview';
import { FinalReport } from './pages/FinalReport';

function App() {
  const [currentStep, setCurrentStep] = useState(0);
  const [threadId, setThreadId] = useState<string | null>(null);

  const handleStartConsultation = (id: string) => {
    setThreadId(id);
    setCurrentStep(1); // Go to QA
  };

  const handleQAComplete = () => {
    setCurrentStep(2); // Go to Physician Review
  };

  const handleReviewComplete = () => {
    setCurrentStep(3); // Go to Report
  };

  const handleReset = () => {
    setThreadId(null);
    setCurrentStep(0);
  };

  return (
    <div className="min-h-screen font-sans bg-slate-50 selection:bg-blue-100">
      <header className="bg-white shadow-sm border-b border-slate-100 sticky top-0 z-10">
        <div className="max-w-5xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center space-x-3 cursor-pointer" onClick={handleReset}>
            <div className="w-10 h-10 bg-gradient-to-br from-blue-600 to-indigo-600 rounded-xl flex items-center justify-center text-white font-bold text-xl shadow-md">
              M
            </div>
            <span className="font-bold text-xl text-slate-800 tracking-tight">MedAgents</span>
          </div>
          {threadId && <span className="text-xs text-slate-400 font-mono bg-slate-100 px-3 py-1 rounded-full">ID: {threadId.substring(0,8)}</span>}
        </div>
      </header>

      <main className="max-w-5xl mx-auto px-6 py-8">
        <div className="mb-10 max-w-3xl mx-auto">
          <StepIndicator currentStep={currentStep} />
        </div>

        {currentStep === 0 && <StartConsultation onNext={handleStartConsultation} />}
        {currentStep === 1 && threadId && <PatientQA threadId={threadId} onNext={handleQAComplete} />}
        {currentStep === 2 && threadId && <PhysicianReview threadId={threadId} onNext={handleReviewComplete} />}
        {currentStep === 3 && threadId && <FinalReport threadId={threadId} onReset={handleReset} />}
      </main>
    </div>
  );
}

export default App;
