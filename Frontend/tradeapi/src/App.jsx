import { useState } from "react";
import SectorForm from "./components/SectorForm";
import ReportViewer from "./components/ReportViewer";

function LoadingSpinner() {
  return (
    <div className="flex items-center gap-3 rounded-lg border border-blue-100 bg-blue-50 px-4 py-3 text-blue-700">
      <div className="h-5 w-5 animate-spin rounded-full border-2 border-blue-200 border-t-blue-600" />
      <span className="text-sm font-medium">Generating analysis...</span>
    </div>
  );
}

export default function App() {
  const [report, setReport] = useState("");
  const [sector, setSector] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAnalyzeResult = ({ sector: selectedSector, report: nextReport, error: nextError }) => {
    setSector(selectedSector);
    setReport(nextReport);
    setError(nextError);
  };

  return (
    <div className="min-h-screen bg-slate-50 px-4 py-8 sm:px-6 lg:px-8">
      <div className="mx-auto flex w-full max-w-4xl flex-col gap-6">
        <header className="text-center">
          <h1 className="text-3xl font-bold text-blue-700 sm:text-4xl">Trade Opportunities Analyzer</h1>
          <p className="mt-2 text-slate-600">
            AI-powered Indian sector analysis from current news headlines.
          </p>
        </header>

        <SectorForm
          loading={loading}
          setLoading={setLoading}
          onStart={() => setError("")}
          onAnalyze={handleAnalyzeResult}
        />

        {loading && <LoadingSpinner />}

        {error && (
          <div className="rounded-lg border border-red-200 bg-red-50 px-4 py-3 text-red-700">
            {error}
          </div>
        )}

        <ReportViewer sector={sector} report={report} />
      </div>
    </div>
  );
}