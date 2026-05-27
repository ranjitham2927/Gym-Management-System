import { Toaster } from "@/components/ui/toaster";
import { Toaster as Sonner } from "@/components/ui/sonner";
import { TooltipProvider } from "@/components/ui/tooltip";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { BrowserRouter, Routes, Route } from "react-router-dom";
import { GymProvider } from "@/contexts/GymContext";
import { Layout } from "@/components/Layout";
import Index from "./pages/Index";
import Members from "./pages/Members";
import Billing from "./pages/Billing";
import Packages from "./pages/Packages";
import Leads from "./pages/Leads";
import Staff from "./pages/Staff";
import Master from "./pages/Master";
import Campaign from "./pages/Campaign";
import Finance from "./pages/Finance";
import Reports from "./pages/Reports";
import Enquiry from "./pages/Enquiry";
import Appointments from "./pages/Appointments";
import NotFound from "./pages/NotFound";

const queryClient = new QueryClient();

const App = () => (
  <QueryClientProvider client={queryClient}>
    <TooltipProvider>
      <GymProvider>
        <Toaster />
        <Sonner />
        <BrowserRouter>
          <Layout>
            <Routes>
              <Route path="/" element={<Index />} />
              <Route path="/members" element={<Members />} />
              <Route path="/billing" element={<Billing />} />
              <Route path="/packages" element={<Packages />} />
              <Route path="/leads" element={<Leads />} />
              <Route path="/staff" element={<Staff />} />
              <Route path="/master" element={<Master />} />
              <Route path="/campaign" element={<Campaign />} />
              <Route path="/finance" element={<Finance />} />
              <Route path="/reports" element={<Reports />} />
              <Route path="/enquiry" element={<Enquiry />} />
              <Route path="/appointments" element={<Appointments />} />
              <Route path="*" element={<NotFound />} />
            </Routes>
          </Layout>
        </BrowserRouter>
      </GymProvider>
    </TooltipProvider>
  </QueryClientProvider>
);

export default App;