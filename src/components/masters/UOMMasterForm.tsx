import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select';
import { Form, FormControl, FormField, FormItem, FormLabel, FormMessage } from '@/components/ui/form';
import { useToast } from '@/hooks/use-toast';
import { Ruler } from 'lucide-react';

const uomSchema = z.object({
  description: z.string().min(1, 'Description is required'),
  displayOrder: z.string().optional(),
  status: z.string().optional(),
});

type UOMFormValues = z.infer<typeof uomSchema>;

const UOMMasterForm = () => {
  const { toast } = useToast();
  
  const form = useForm<UOMFormValues>({
    resolver: zodResolver(uomSchema),
    defaultValues: {
      description: '',
      displayOrder: '',
      status: 'active',
    },
  });

  const onSubmit = (data: UOMFormValues) => {
    console.log('UOM data:', data);
    toast({
      title: 'Success',
      description: 'Unit of Measurement has been added successfully!',
    });
    form.reset();
  };

  const handleReset = () => {
    form.reset();
    toast({
      title: 'Form Reset',
      description: 'All fields have been cleared.',
    });
  };

  return (
    <Card>
      <CardHeader>
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-lg bg-gradient-to-br from-cyan-500 to-cyan-600 flex items-center justify-center">
            <Ruler className="h-5 w-5 text-white" />
          </div>
          <CardTitle>Add Unit of Measurement</CardTitle>
        </div>
      </CardHeader>
      <CardContent>
        <Form {...form}>
          <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-4">
            <FormField
              control={form.control}
              name="description"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Description *</FormLabel>
                  <FormControl>
                    <Input placeholder="e.g., Kilogram, Liters, Pieces" {...field} />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <FormField
                control={form.control}
                name="displayOrder"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Display Order</FormLabel>
                    <FormControl>
                      <Input type="number" placeholder="Enter display order" {...field} />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />

              <FormField
                control={form.control}
                name="status"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Status</FormLabel>
                    <Select onValueChange={field.onChange} value={field.value}>
                      <FormControl>
                        <SelectTrigger>
                          <SelectValue placeholder="Select status" />
                        </SelectTrigger>
                      </FormControl>
                      <SelectContent>
                        <SelectItem value="active">Active</SelectItem>
                        <SelectItem value="inactive">Inactive</SelectItem>
                      </SelectContent>
                    </Select>
                    <FormMessage />
                  </FormItem>
                )}
              />
            </div>

            <div className="flex gap-3 pt-4">
              <Button type="submit" className="flex-1">Submit</Button>
              <Button type="button" variant="outline" className="flex-1" onClick={handleReset}>Reset</Button>
            </div>
          </form>
        </Form>
      </CardContent>
    </Card>
  );
};

export default UOMMasterForm;
