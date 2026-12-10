-- Migracja startowa: schemat istniejących tabel.
-- Tabele zostały wcześniej utworzone w panelu Supabase i zawierają dane z CSV,
-- dlatego wszędzie jest "if not exists". Na produkcji ta migracja nic nie zmienia.

create table if not exists public.stops (
  stop_id integer not null,
  stop_name character varying(50) null,
  street character varying(50) null,
  zone character varying(1) null,
  on_request boolean null,
  constraint stops_pkey primary key (stop_id)
);

create table if not exists public.employees (
  first_name character varying NOT null,
  last_name character varying NOT null,
  eid integer NOT null,
  raports_to integer ON DEFAULT SET null,
  driving_permissions character varying ON DEFAULT SET null,
  constraint employees_pkey primary key (eid)
);

create table if not exists public.vehicles (
  vehicle_id integer not null,
  driving_permissions character varying(25) null,
  type character varying(25) null,
  name character varying(50) null,
  year_of_production integer null,
  quantity integer null,
  capacity integer null,
  is_accessible boolean null,
  constraint vehicles_pkey primary key (vehicle_id),
  constraint vehicles_capacity_check check (capacity >= 0),
  constraint vehicles_quantity_check check (quantity >= 0),
  constraint vehicles_year_of_production_check check (year_of_production > 1800)
);

create table if not exists public.lines (
  line_id integer not null,
  line_number integer null,
  type character varying(40) null,
  first_stop_id integer null,
  last_stop_id integer null,
  is_nightly boolean null,
  constraint lines_pkey primary key (line_id),
  constraint lines_first_stop_id_fkey foreign key (first_stop_id) references public.stops (stop_id),
  constraint lines_last_stop_id_fkey foreign key (last_stop_id) references public.stops (stop_id)
);

create table if not exists public.trips (
  trip_id integer not null,
  line_id integer null,
  last_stop_id integer null,
  constraint trips_pkey primary key (trip_id),
  constraint trips_last_stop_id_fkey foreign key (last_stop_id) references public.stops (stop_id),
  constraint trips_line_id_fkey foreign key (line_id) references public.lines (line_id)
);

create table if not exists public.departures (
  dep_id integer not null,
  trip_id integer null,
  stop_id integer null,
  departure_time time without time zone null,
  stop_sequence integer null,
  constraint departures_pkey primary key (dep_id),
  constraint c1 foreign key (stop_id) references public.stops (stop_id),
  constraint c2 foreign key (trip_id) references public.trips (trip_id)
);
