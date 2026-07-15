import React, { useState } from 'react';
import { startSession, startConsultation } from '../api/consultation';

interface Props {
  onNext: (threadId: string) => void;
}

export const StartConsultation: React.FC<Props> = ({ onNext }) => {
  const [step, setStep] = useState<1 | 2>(1);
  const [patientCase, setPatientCase] = useState("");
  const [patientInfo, setPatientInfo] = useState({ name: "", age: "", weight: "", history: "" });
  const [loading, setLoading] = useState(false);

  const handleNextStep = () => {
    if (patientCase.trim()) {
      setStep(2);
    }
  };

  const handleStart = async () => {
    if (!patientCase.trim()) return;
    setLoading(true);
    try {
      const { thread_id } = await startSession();
      await startConsultation(thread_id, patientCase, patientInfo);
      onNext(thread_id);
    } catch (e) {
      console.error(e);
      alert("Erreur lors du démarrage de la session.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="max-w-xl mx-auto text-center mt-12 animate-fade-in">
      <h1 className="text-4xl font-extrabold text-slate-900 mb-4 tracking-tight">
        Système d'Orientation <span className="text-blue-600">Clinique</span>
      </h1>
      <p className="text-slate-600 mb-8 text-lg">
        Décrivez vos symptômes initiaux pour démarrer la phase de diagnostic préliminaire assistée par IA.
      </p>
      <div className="bg-white p-8 rounded-3xl shadow-2xl border border-slate-100">
        {step === 1 ? (
          <div className="animate-fade-in">
            <textarea
              value={patientCase}
              onChange={e => setPatientCase(e.target.value)}
              placeholder="Ex: Je tousse depuis 3 jours avec un léger mal de gorge..."
              className="w-full p-5 border border-slate-200 rounded-2xl focus:ring-4 focus:ring-blue-100 focus:border-blue-500 outline-none transition-all resize-none min-h-[150px] text-slate-700 text-lg"
            />
            <button
              onClick={handleNextStep}
              disabled={!patientCase.trim()}
              className="mt-6 w-full bg-slate-800 hover:bg-slate-900 text-white font-bold py-4 px-6 rounded-2xl transition-all transform hover:scale-[1.02] shadow-lg disabled:opacity-50 disabled:transform-none"
            >
              Suivant
            </button>
          </div>
        ) : (
          <div className="animate-fade-in text-left space-y-4">
            <h3 className="text-xl font-bold text-slate-800 mb-4">Informations du patient</h3>
            <input
              type="text"
              placeholder="Nom complet"
              value={patientInfo.name}
              onChange={e => setPatientInfo({...patientInfo, name: e.target.value})}
              className="w-full p-4 border border-slate-200 rounded-xl focus:ring-2 focus:ring-blue-100 focus:border-blue-500 outline-none"
            />
            <div className="flex gap-4">
              <input
                type="text"
                placeholder="Âge"
                value={patientInfo.age}
                onChange={e => setPatientInfo({...patientInfo, age: e.target.value})}
                className="w-1/2 p-4 border border-slate-200 rounded-xl focus:ring-2 focus:ring-blue-100 focus:border-blue-500 outline-none"
              />
              <input
                type="text"
                placeholder="Poids (ex: 70kg)"
                value={patientInfo.weight}
                onChange={e => setPatientInfo({...patientInfo, weight: e.target.value})}
                className="w-1/2 p-4 border border-slate-200 rounded-xl focus:ring-2 focus:ring-blue-100 focus:border-blue-500 outline-none"
              />
            </div>
            <textarea
              placeholder="Antécédents médicaux (optionnel)"
              value={patientInfo.history}
              onChange={e => setPatientInfo({...patientInfo, history: e.target.value})}
              className="w-full p-4 border border-slate-200 rounded-xl focus:ring-2 focus:ring-blue-100 focus:border-blue-500 outline-none resize-none min-h-[100px]"
            />
            <div className="flex gap-4 mt-6">
              <button
                onClick={() => setStep(1)}
                className="w-1/3 bg-slate-100 hover:bg-slate-200 text-slate-700 font-bold py-4 px-6 rounded-2xl transition-all"
              >
                Retour
              </button>
              <button
                onClick={handleStart}
                disabled={loading}
                className="w-2/3 bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white font-bold py-4 px-6 rounded-2xl transition-all transform hover:scale-[1.02] shadow-lg shadow-blue-500/30 disabled:opacity-50 disabled:transform-none"
              >
                {loading ? "Initialisation..." : "Démarrer la consultation"}
              </button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
};
