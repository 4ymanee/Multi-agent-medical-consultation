import React from 'react';

export const StepIndicator = ({ currentStep }: { currentStep: number }) => {
  const steps = ["Saisie", "Questions", "Revue Médecin", "Rapport"];
  
  return (
    <div className="w-full py-6">
      <div className="flex items-center justify-between relative">
        <div className="absolute left-0 top-1/2 -translate-y-1/2 w-full h-1 bg-slate-200 -z-10"></div>
        {steps.map((step, index) => {
          const isActive = index === currentStep;
          const isPast = index < currentStep;
          return (
            <div key={step} className="flex flex-col items-center">
              <div className={`w-8 h-8 rounded-full flex items-center justify-center text-sm font-bold border-4 
                ${isActive ? 'bg-blue-600 border-blue-200 text-white' : 
                  isPast ? 'bg-green-500 border-green-200 text-white' : 'bg-white border-slate-200 text-slate-400'}`}>
                {index + 1}
              </div>
              <span className={`mt-2 text-xs font-semibold ${isActive ? 'text-blue-600' : isPast ? 'text-green-500' : 'text-slate-400'}`}>
                {step}
              </span>
            </div>
          );
        })}
      </div>
    </div>
  );
};
