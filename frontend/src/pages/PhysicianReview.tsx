import React, { useState, useEffect } from 'react';
import { getState, resumeWithTreatment } from '../api/consultation';
import type { ConsultationState } from '../api/consultation';

interface Props {
  threadId: string;
  onNext: () => void;
}

export const PhysicianReview: React.FC<Props> = ({ threadId, onNext }) => {
  const [state, setState] = useState<ConsultationState | null>(null);
  const [treatment, setTreatment] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchState = async () => {
      try {
        const data = await getState(threadId);
        setState(data);
      } catch (e) {
        console.error(e);
      } finally {
        setLoading(false);
      }
    };
    fetchState();
  }, [threadId]);

  const handleSubmit = async () => {
    if (!treatment.trim()) return;
    setLoading(true);
    try {
      await resumeWithTreatment(threadId, treatment);
      onNext();
    } catch (e) {
      console.error(e);
      setLoading(false);
    }
  };

  if (loading) return <div className="text-center mt-20 text-slate-500">Chargement du dossier patient...</div>;
  if (!state) return null;

  return (
    <div className="max-w-4xl mx-auto mt-8 animate-fade-in">
      <div className="bg-white rounded-3xl shadow-xl overflow-hidden border border-slate-100 flex flex-col md:flex-row">
        
        {/* Left Side: Patient Data */}
        <div className="w-full md:w-1/2 bg-slate-50 p-8 border-r border-slate-100">
          <h2 className="text-2xl font-bold text-slate-800 mb-6 flex items-center">
            <span className="w-8 h-8 rounded-lg bg-blue-100 text-blue-600 flex items-center justify-center mr-3 text-sm">📋</span>
            Dossier Patient
          </h2>
          
          <div className="space-y-6">
            <div>
              <h3 className="text-sm font-bold text-slate-400 uppercase tracking-wider mb-2">Synthèse Préliminaire</h3>
              <p className="text-slate-700 bg-white p-4 rounded-xl border border-slate-200">{state.diagnostic_summary || "Non disponible"}</p>
            </div>
            
            <div>
              <h3 className="text-sm font-bold text-slate-400 uppercase tracking-wider mb-2">Recommandation Intermédiaire</h3>
              <p className="text-slate-700 bg-white p-4 rounded-xl border border-slate-200">{state.interim_care || "Non disponible"}</p>
            </div>
          </div>
        </div>

        {/* Right Side: Physician Input */}
        <div className="w-full md:w-1/2 p-8">
          <h2 className="text-2xl font-bold text-slate-800 mb-6 flex items-center">
            <span className="w-8 h-8 rounded-lg bg-indigo-100 text-indigo-600 flex items-center justify-center mr-3 text-sm">⚕️</span>
            Revue Médicale
          </h2>
          
          <div className="flex flex-col gap-6">
            <label className="text-sm font-bold text-slate-600 mb-2 block">
              Conduite à tenir / Traitement prescrit
            </label>
            <textarea
              value={treatment}
              onChange={(e) => setTreatment(e.target.value)}
              placeholder="Saisissez votre avis médical, les prescriptions ou recommandations de suivi..."
              className="w-full p-4 border border-slate-200 rounded-xl focus:ring-2 focus:ring-indigo-500 focus:border-transparent outline-none transition-all resize-none min-h-[200px]"
            />
            
            <button
              onClick={handleSubmit}
              disabled={!treatment.trim() || loading}
              className="w-full bg-gradient-to-r from-indigo-600 to-blue-600 hover:from-indigo-700 hover:to-blue-700 text-white font-bold py-4 px-6 rounded-xl transition-all shadow-lg shadow-indigo-500/30 disabled:opacity-50"
            >
              Valider et générer le rapport
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};
