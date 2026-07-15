import React, { useState, useEffect } from 'react';
import { getReport } from '../api/consultation';
import { ReportViewer } from '../components/ReportViewer';

interface Props {
  threadId: string;
  onReset: () => void;
}

export const FinalReport: React.FC<Props> = ({ threadId, onReset }) => {
  const [report, setReport] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchReport = async () => {
      try {
        const data = await getReport(threadId);
        setReport(data.final_report);
      } catch (e) {
        console.error(e);
      } finally {
        setLoading(false);
      }
    };
    fetchReport();
  }, [threadId]);

  if (loading) return <div className="text-center mt-20 text-slate-500 animate-pulse">Génération du rapport en cours...</div>;
  if (!report) return <div className="text-center mt-20 text-red-500">Erreur lors de la récupération du rapport.</div>;

  return (
    <div className="max-w-5xl mx-auto mt-8 animate-fade-in pb-12">
      <div className="flex justify-end mb-6">
        <button
          onClick={onReset}
          className="bg-white hover:bg-slate-50 text-slate-700 font-semibold py-2 px-6 rounded-lg shadow-sm border border-slate-200 transition-colors"
        >
          + Nouvelle Consultation
        </button>
      </div>
      <ReportViewer report={report} />
    </div>
  );
};
