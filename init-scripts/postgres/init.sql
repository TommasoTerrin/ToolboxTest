-- Create Tables
CREATE TABLE "Artist" (
    "ArtistId" INT PRIMARY KEY,
    "Name" VARCHAR(120)
);

CREATE TABLE "Album" (
    "AlbumId" INT PRIMARY KEY,
    "Title" VARCHAR(160),
    "ArtistId" INT,
    FOREIGN KEY ("ArtistId") REFERENCES "Artist" ("ArtistId")
);

-- Seed Data (Relational)
INSERT INTO "Artist" ("ArtistId", "Name") VALUES 
(1, 'AC/DC'),
(2, 'Accept'),
(3, 'Aerosmith'),
(4, 'Alanis Morissette'),
(5, 'Alice In Chains'),
(6, 'Antônio Carlos Jobim');

INSERT INTO "Album" ("AlbumId", "Title", "ArtistId") VALUES
(1, 'For Those About To Rock We Salute You', 1),
(2, 'Balls to the Wall', 2),
(3, 'Restless and Wild', 2),
(4, 'Let There Be Rock', 1),
(5, 'Big Ones', 3),
(6, 'Jagged Little Pill', 4),
(7, 'Facelift', 5),
(8, 'Warner 25 Anos', 6);
